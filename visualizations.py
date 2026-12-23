import pandas as pd
import plotly.express as px


# 1. Product-wise Revenue Chart
def product_revenue_chart(df):

    product_data = df.groupby("Product", as_index=False)["Revenue"].sum()

    fig = px.bar(
        product_data,
        x="Product",
        y="Revenue",
        title="Product-wise Revenue",
        color="Product",
        text_auto=True
    )

    fig.update_layout(
        xaxis_title="Product",
        yaxis_title="Revenue (₹)"
    )

    return fig


# 2. Monthly Sales Chart
def monthly_sales_chart(df):

    month_order = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    monthly_data = df.groupby("Month", as_index=False)["Revenue"].sum()

    monthly_data["Month"] = pd.Categorical(
        monthly_data["Month"],
        categories=month_order,
        ordered=True
    )

    monthly_data = monthly_data.sort_values("Month")

    fig = px.line(
        monthly_data,
        x="Month",
        y="Revenue",
        title="Monthly Sales Trend",
        markers=True
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue (₹)"
    )

    return fig


# 3. Region-wise Revenue Chart
def region_revenue_chart(df):

    region_data = df.groupby("Region", as_index=False)["Revenue"].sum()

    fig = px.pie(
        region_data,
        names="Region",
        values="Revenue",
        title="Region-wise Revenue",
        hole=0.4
    )

    return fig


# 4. Product Quantity Chart
def product_quantity_chart(df):

    quantity_data = df.groupby("Product", as_index=False)["Quantity"].sum()

    fig = px.bar(
        quantity_data,
        x="Product",
        y="Quantity",
        title="Product-wise Quantity Sold",
        color="Product",
        text_auto=True
    )

    return fig
