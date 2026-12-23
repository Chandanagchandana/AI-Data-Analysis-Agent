
import streamlit as st
import pandas as pd
import numpy as np
import html

from ai_agent import run_data_agent

from visualizations import (
    product_revenue_chart,
    monthly_sales_chart,
    region_revenue_chart,
    product_quantity_chart
)

from data_analysis import analyze_sales


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Data Analysis Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. DARK CHART STYLING FUNCTION
# ==========================================

def apply_dark_chart_style(fig):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#000000",
        plot_bgcolor="#000000",

        font=dict(
            family="Arial",
            size=13,
            color="#FFFFFF"
        ),

        title=dict(
            font=dict(
                size=18,
                color="#FFFFFF"
            )
        ),

        legend=dict(
            font=dict(
                size=12,
                color="#FFFFFF"
            ),
            title=dict(
                font=dict(color="#FFFFFF")
            ),
            bgcolor="#000000"
        ),

        hoverlabel=dict(
            bgcolor="#222222",
            font=dict(
                color="#FFFFFF",
                size=13
            )
        ),

        margin=dict(
            l=55,
            r=35,
            t=65,
            b=55
        )
    )

    # X-axis styling
    fig.update_xaxes(
        tickfont=dict(
            color="#FFFFFF",
            size=12
        ),
        title_font=dict(
            color="#FFFFFF",
            size=14
        ),
        showgrid=False,
        showline=True,
        linecolor="#777777",
        zerolinecolor="#555555"
    )

    # Y-axis styling
    fig.update_yaxes(
        tickfont=dict(
            color="#FFFFFF",
            size=12
        ),
        title_font=dict(
            color="#FFFFFF",
            size=14
        ),
        gridcolor="#333333",
        gridwidth=1,
        showline=False,
        zerolinecolor="#555555"
    )

    # Chart data labels
    fig.update_traces(
        textfont=dict(
            color="#FFFFFF",
            size=12
        )
    )

    # Chart annotations
    fig.update_annotations(
        font=dict(
            color="#FFFFFF",
            size=12
        )
    )

    return fig


# ==========================================
# 3. DASHBOARD CSS
# ==========================================

st.markdown("""
<style>

/* Main background */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #000000 !important;
    color: #FFFFFF !important;
}

header[data-testid="stHeader"] {
    background-color: #000000 !important;
}


/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #000000 !important;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}


/* Headings */

h1, h2, h3, h4, h5 {
    color: #FFFFFF !important;
}


/* General text */

.stApp p,
.stApp label,
.stApp li {
    color: #FFFFFF !important;
}


/* Captions */

.stCaption {
    color: #CCCCCC !important;
}


/* Metric cards */

[data-testid="stMetric"] {
    background-color: #111111 !important;
    border: 1px solid #333333 !important;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: #FFFFFF !important;
}


/* CSV upload area */

[data-testid="stFileUploader"] {
    color: #FFFFFF !important;
}

[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] label p {
    color: #FFFFFF !important;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #111111 !important;
    border: 1px solid #444444 !important;
    border-radius: 10px !important;
}

[data-testid="stFileUploaderDropzone"] * {
    color: #FFFFFF !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background-color: #222222 !important;
    color: #FFFFFF !important;
    border: 1px solid #666666 !important;
}


/* Uploaded file */

[data-testid="stFileUploaderFile"] {
    background-color: #111111 !important;
    border: 1px solid #444444 !important;
    border-radius: 10px !important;
    color: #FFFFFF !important;
}

[data-testid="stFileUploaderFile"] * {
    color: #FFFFFF !important;
}


/* Text input */

.stTextInput input {
    background-color: #111111 !important;
    color: #FFFFFF !important;
    border: 1px solid #555555 !important;
    border-radius: 8px !important;
}

.stTextInput input::placeholder {
    color: #AAAAAA !important;
}


/* Buttons */

.stButton > button {
    background-color: #222222 !important;
    color: #FFFFFF !important;
    border: 1px solid #666666 !important;
    border-radius: 8px !important;
    padding: 8px 18px;
}

.stButton > button:hover {
    background-color: #444444 !important;
    border: 1px solid #FFFFFF !important;
}


/* Tables */

[data-testid="stDataFrame"] {
    background-color: #000000 !important;
    border: 1px solid #333333 !important;
}


/* Alerts */

[data-testid="stAlert"] {
    background-color: #111111 !important;
    border: 1px solid #444444 !important;
}

[data-testid="stAlert"] * {
    color: #FFFFFF !important;
}


/* Blue upload instruction */

.upload-info-box {
    background-color: #EAF3FF !important;
    color: #2457A6 !important;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #C5DCFF;
    font-size: 17px;
    font-weight: 500;
    margin-top: 12px;
}


/* Success message */

.success-message {
    background-color: #111111 !important;
    color: #FFFFFF !important;
    border: 1px solid #16A34A !important;
    border-left: 5px solid #16A34A !important;
    border-radius: 10px;
    padding: 18px 20px;
    font-size: 16px;
    font-weight: 600;
    margin: 12px 0;
}


/* Best selling product */

.best-product-box {
    background-color: #111111 !important;
    color: #FFFFFF !important;
    border: 1px solid #16A34A !important;
    border-left: 5px solid #16A34A !important;
    border-radius: 10px;
    padding: 20px;
    font-size: 18px;
    font-weight: 600;
    margin-bottom: 20px;
}


/* AI response */

.ai-response-box {
    background-color: #111111 !important;
    color: #FFFFFF !important;
    border: 1px solid #444444 !important;
    border-radius: 12px;
    padding: 25px;
    font-size: 16px;
    line-height: 1.8;
    margin-top: 10px;
    white-space: pre-wrap;
}


/* Dividers */

hr {
    border-color: #444444 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. SIDEBAR
# ==========================================

st.sidebar.title("🤖 AI Analytics")

st.sidebar.markdown("---")

st.sidebar.subheader("About Project")

st.sidebar.write(
    "An AI-powered data analysis platform "
    "that helps users explore datasets, "
    "visualize trends and generate insights."
)

st.sidebar.markdown("---")

st.sidebar.subheader("Technologies")

st.sidebar.markdown("""
- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Google Gemini AI
- LangChain
""")

st.sidebar.markdown("---")

st.sidebar.caption(
    "AI Data Analysis Agent | Version 1.0"
)


# ==========================================
# 5. DASHBOARD HEADER
# ==========================================

st.title("🤖 AI Data Analysis Dashboard")

st.write(
    "Welcome! Upload your dataset and transform "
    "your data into meaningful business insights."
)

st.caption(
    "Powered by Python • Streamlit • Gemini AI"
)

st.divider()


# ==========================================
# 6. CSV UPLOAD
# ==========================================

uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)


if uploaded_file is not None:

    # TEST 1: EMPTY FILE

    if uploaded_file.size == 0:
        st.error("The uploaded CSV file is empty.")
        st.stop()


    # TEST 2: READ CSV

    try:
        df = pd.read_csv(uploaded_file)

    except pd.errors.EmptyDataError:
        st.error("The CSV file contains no data.")
        st.stop()

    except pd.errors.ParserError:
        st.error("Invalid CSV format.")
        st.stop()

    except UnicodeDecodeError:
        st.error(
            "Unable to read the file. "
            "Please upload a UTF-8 CSV file."
        )
        st.stop()

    except Exception as e:
        st.error(f"Unable to read CSV: {e}")
        st.stop()


    # TEST 3: EMPTY DATASET

    if df.empty:
        st.error(
            "The uploaded CSV has no data rows."
        )
        st.stop()


    # TEST 4: COLUMN NAMES

    df.columns = df.columns.map(
        lambda column: str(column).strip()
    )

    if df.columns.duplicated().any():
        st.error("Duplicate column names found.")
        st.stop()


    # TEST 5: REQUIRED COLUMNS

    required_columns = [
        "Product",
        "Region",
        "Quantity",
        "Price",
        "Month"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:

        st.error(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

        st.warning(
            "Required columns: Product, Region, "
            "Quantity, Price and Month."
        )

        st.stop()


    # TEST 6: MISSING VALUES

    for column in required_columns:

        if df[column].dtype == "object":

            df[column] = df[column].replace(
                r"^\s*$",
                pd.NA,
                regex=True
            )

    missing_values = df[required_columns].isna().sum()

    columns_with_missing = missing_values[
        missing_values > 0
    ]

    if not columns_with_missing.empty:

        st.error(
            "Missing values found in required columns."
        )

        st.write(columns_with_missing)

        st.warning(
            "Correct the missing values and upload again."
        )

        st.stop()


    # TEST 7: NUMERIC VALUES

    for column in ["Quantity", "Price"]:

        original_values = df[column].copy()

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        invalid_values = (
            original_values.notna() & df[column].isna()
        )

        if invalid_values.any():

            st.error(
                f"Invalid numeric values in {column}."
            )

            st.stop()


    # TEST 8: INFINITE VALUES

    for column in ["Quantity", "Price"]:

        if not np.isfinite(df[column]).all():

            st.error(
                f"Infinite or invalid values in {column}."
            )

            st.stop()


    # TEST 9: NEGATIVE VALUES

    if (df["Quantity"] < 0).any():

        st.error("Quantity cannot be negative.")
        st.stop()

    if (df["Price"] < 0).any():

        st.error("Price cannot be negative.")
        st.stop()


    # VALIDATION SUCCESS

    st.markdown("""
    <div class="success-message">
        ✅ Dataset uploaded and validated successfully!
    </div>
    """, unsafe_allow_html=True)


    # ======================================
    # 7. DATASET OVERVIEW
    # ======================================

    st.header("📁 Dataset Overview")

    st.subheader("Dataset Preview")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.subheader("Dataset Information")

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Rows",
        df.shape[0]
    )

    col2.metric(
        "Total Columns",
        df.shape[1]
    )

    st.divider()


    # ======================================
    # 8. SALES ANALYSIS
    # ======================================

    results = analyze_sales(df.copy())

    st.header("📊 Sales Analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Revenue",
        f"₹{results['total_revenue']:,.2f}"
    )

    col2.metric(
        "Quantity Sold",
        results["total_quantity"]
    )

    col3.metric(
        "Average Order Value",
        f"₹{results['average_order_value']:,.2f}"
    )


    # BEST SELLING PRODUCT

    st.subheader("🏆 Best Selling Product")

    best_product = html.escape(
        str(results["best_selling_product"])
    )

    st.markdown(
        f"""
        <div class="best-product-box">
            🏆 {best_product}
        </div>
        """,
        unsafe_allow_html=True
    )


    # PRODUCT AND REGION TABLES

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Product-wise Revenue")

        st.dataframe(
            results["product_revenue"],
            use_container_width=True
        )

    with col2:

        st.subheader("Region-wise Revenue")

        st.dataframe(
            results["region_revenue"],
            use_container_width=True
        )


    # DATA QUALITY

    col1, col2 = st.columns(2)

    col1.metric(
        "Missing Values",
        results["missing_values"]
    )

    col2.metric(
        "Duplicate Records",
        results["duplicate_records"]
    )

    st.divider()


    # ======================================
    # 9. DATA VISUALIZATIONS
    # ======================================

    st.header("📈 Sales Data Visualizations")

    chart_df = df.copy()

    chart_df["Revenue"] = (
        chart_df["Quantity"] * chart_df["Price"]
    )


    # CHART 1 AND CHART 2

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Product-wise Revenue")

        fig1 = product_revenue_chart(chart_df)

        fig1 = apply_dark_chart_style(fig1)

        st.plotly_chart(
            fig1,
            use_container_width=True,
            theme=None
        )

    with col2:

        st.subheader("Monthly Sales Trend")

        fig2 = monthly_sales_chart(chart_df)

        fig2 = apply_dark_chart_style(fig2)

        st.plotly_chart(
            fig2,
            use_container_width=True,
            theme=None
        )


    # CHART 3 AND CHART 4

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Region-wise Revenue")

        fig3 = region_revenue_chart(chart_df)

        fig3 = apply_dark_chart_style(fig3)

        st.plotly_chart(
            fig3,
            use_container_width=True,
            theme=None
        )

    with col2:

        st.subheader("Product-wise Quantity Sold")

        fig4 = product_quantity_chart(chart_df)

        fig4 = apply_dark_chart_style(fig4)

        st.plotly_chart(
            fig4,
            use_container_width=True,
            theme=None
        )

    st.divider()


    # ======================================
    # 10. AI DATA ANALYSIS AGENT
    # ======================================

    st.header("🧠 AI Data Analysis Agent")

    st.write(
        "Ask questions about your sales dataset. "
        "The AI agent can use Python tools to analyze "
        "your data and provide insights."
    )

    question = st.text_input(
        "Ask your question:",
        placeholder="Which region generated the highest revenue?"
    )

    if st.button("🚀 Analyze with AI Agent"):

        if question.strip():

            with st.spinner(
                "AI Agent is analyzing your data..."
            ):

                try:

                    answer = run_data_agent(
                        df,
                        question
                    )

                    st.subheader("AI Agent Response")

                    safe_answer = html.escape(
                        str(answer)
                    )

                    st.markdown(
                        f"""
                        <div class="ai-response-box">
                            {safe_answer}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                except Exception as e:

                    st.error(
                        f"Agent Error: {e}"
                    )

        else:

            st.warning(
                "Please enter your question."
            )


# ==========================================
# 11. NO FILE UPLOADED
# ==========================================

else:

    st.markdown("""
    <div class="upload-info-box">
        👆 Upload a CSV file to start analyzing your data.
    </div>
    """, unsafe_allow_html=True)
