
import os
import pandas as pd

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import ToolMessage

# Load API key
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key
)


# Prepare dataset
def prepare_data(df):

    data = df.copy()

    if "Revenue" not in data.columns:
        if "Quantity" in data.columns and "Price" in data.columns:
            data["Revenue"] = data["Quantity"] * data["Price"]

    return data


# Create Python tools
def create_data_tools(df):

    data = prepare_data(df)

    @tool
    def total_revenue() -> str:
        """Calculate total revenue and total quantity sold."""

        revenue = data["Revenue"].sum()
        quantity = data["Quantity"].sum()

        return (
            f"Total revenue: {revenue:.2f}. "
            f"Total quantity sold: {quantity}."
        )

    @tool
    def product_analysis() -> str:
        """Analyze product-wise revenue and identify the highest revenue product."""

        result = (
            data.groupby("Product")["Revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        return result.to_string()

    @tool
    def region_analysis() -> str:
        """Compare revenue across different sales regions."""

        result = (
            data.groupby("Region")["Revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        return result.to_string()

    @tool
    def monthly_analysis() -> str:
        """Analyze monthly revenue and identify the highest sales month."""

        result = (
            data.groupby("Month")["Revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        return result.to_string()

    return [
        total_revenue,
        product_analysis,
        region_analysis,
        monthly_analysis
    ]


# Run the AI Agent
def run_data_agent(df, question):

    tools = create_data_tools(df)

    tool_map = {
        item.name: item
        for item in tools
    }

    # Give tools to Gemini
    agent_llm = llm.bind_tools(tools)

    messages = [
        (
            "system",
            """
            You are an intelligent sales data analysis agent.

            You have access to Python tools for analyzing sales data.

            Instructions:
            1. Understand the user's question.
            2. Select and execute the relevant tool.
            3. Use actual tool results in your answer.
            4. Never invent sales figures.
            5. Explain results in simple English.
            6. If the question needs multiple tools,
               you may call multiple tools.
            7. If the question is unrelated to the dataset,
               explain that politely.
            """
        ),
        ("human", question)
    ]

    # Agent reasoning and tool execution loop
    for step in range(5):

        response = agent_llm.invoke(messages)

        messages.append(response)

        # Check whether Gemini requested a tool
        if not response.tool_calls:
            content = response.content

            if isinstance(content, str):
                return content

            if isinstance(content, list):
                return "\n".join(
                    item["text"]
                    for item in content
                    if isinstance(item, dict)
                    and item.get("type") == "text"
                )

            return str(content)

        # Execute selected tools
        for tool_call in response.tool_calls:

            selected_tool = tool_map.get(tool_call["name"])

            if selected_tool is None:
                raise ValueError("Unknown tool requested by Gemini.")

            result = selected_tool.invoke(tool_call["args"])

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                )
            )

    return "The agent reached its maximum tool execution steps."
