import streamlit as st
import pandas as pd
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO
import sqlite3




# SQLite Database Connection
def get_db_connection():
    connection = sqlite3.connect("sales_data.db")
    return connection




# Page Configuration
st.set_page_config(
    page_title="GenAI Data Analyst Agent",
    page_icon="📊",
    layout="wide"
)
# Dashboard Theme
st.markdown("""
<style>
.stApp {
    background-color: #111528;
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background-color: #191F38;
}

[data-testid="stMetric"] {
    background-color: #202944;
    padding: 20px;
    border-radius: 15px;
    border-left: 4px solid #A855F7;
}

h1, h2, h3 {
    color: #FFFFFF;
}

p, label {
    color: #D1D5DB;
}
</style>
""", unsafe_allow_html=True)

# Project Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "GenAI_Analyst_Agent_Sales_Dataset.csv"

# Load Dataset
@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


try:
    df = load_data()

    # Store Dataset in SQLite Database
    conn = sqlite3.connect("sales_data.db")
    df.to_sql("sales", conn, if_exists="replace", index=False)
    conn.close()

except FileNotFoundError:
    st.error(f"Dataset not found: {DATA_PATH}")
    st.stop()

# Required Columns Check
required_columns = ["Region", "Category", "Sales_INR", "Profit_INR", "Quantity"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()

# Convert Numeric Columns
for col in ["Sales_INR", "Profit_INR", "Quantity"]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# Dashboard Title
st.title("📊 GenAI Data Analyst Agent")
st.caption("Interactive Sales Analytics Dashboard")

# Dataset Overview
st.markdown("## Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#9333EA,#C084FC);
    padding:25px;border-radius:15px;color:white;">
    <h4>Total Orders</h4>
    <h1>{len(df):,}</h1>
    </div>
    """, unsafe_allow_html=True)

with col2:
    customer_col = next(
        (c for c in df.columns if c.lower() in
         ["customer_id", "customerid", "customer"]),
        None
    )
    total_customers = (
        df[customer_col].nunique()
        if customer_col else 0
    )
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#059669,#34D399);
    padding:25px;border-radius:15px;color:white;">
    <h4>Total Customers</h4>
    <h1>{total_customers:,}</h1>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#EA580C,#FBBF24);
    padding:25px;border-radius:15px;color:white;">
    <h4>Total Columns</h4>
    <h1>{len(df.columns):,}</h1>
    </div>
    """, unsafe_allow_html=True)

# Interactive Filters
st.markdown("## Interactive Filters")

filter_col1, filter_col2 = st.columns(2)

with filter_col1:
    selected_region = st.multiselect(
        "Select Region",
        options=sorted(df["Region"].dropna().unique()),
        default=sorted(df["Region"].dropna().unique())
    )

with filter_col2:
    selected_category = st.multiselect(
        "Select Category",
        options=sorted(df["Category"].dropna().unique()),
        default=sorted(df["Category"].dropna().unique())
    )

# Apply Filters BEFORE KPIs
filtered_df = df[
    (df["Region"].isin(selected_region)) &
    (df["Category"].isin(selected_category))
].copy()

# SQL Analysis
st.markdown("## 🗄️ SQL-Based Sales Analysis")

try:
    conn = get_db_connection()

    sql_summary = pd.read_sql_query("""
        SELECT
            Region,
            SUM(CAST(Sales_INR AS DECIMAL(12,2))) AS Total_Sales,
            SUM(CAST(Profit_INR AS DECIMAL(12,2))) AS Total_Profit
        FROM sales
        GROUP BY Region
        ORDER BY Total_Sales DESC
    """, conn)

    conn.close()

    st.dataframe(sql_summary, use_container_width=True)

except Exception as e:
    st.error(f"SQL Analysis Error: {e}")

# Business Performance
st.markdown("## 📊 Business Performance")

total_sales = filtered_df["Sales_INR"].sum()
total_profit = filtered_df["Profit_INR"].sum()
total_quantity = int(filtered_df["Quantity"].sum())
total_customers = filtered_df["Customer_ID"].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#2563EB,#60A5FA);
    padding:20px;border-radius:15px;color:white;">
    <p>Total Sales</p>
    <h2>₹{:,.0f}</h2>
    </div>
    """.format(total_sales), unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#059669,#34D399);
    padding:20px;border-radius:15px;color:white;">
    <p>Total Profit</p>
    <h2>₹{:,.0f}</h2>
    </div>
    """.format(total_profit), unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#7C3AED,#A78BFA);
    padding:20px;border-radius:15px;color:white;">
    <p>Total Quantity</p>
    <h2>{:,}</h2>
    </div>
    """.format(total_quantity), unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#EA580C,#FB923C);
    padding:20px;border-radius:15px;color:white;">
    <p>Total Customers</p>
    <h2>{:,}</h2>
    </div>
    """.format(total_customers), unsafe_allow_html=True)

# Sales Analysis Charts
st.markdown("## Sales Analysis")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown("### Sales by Category")

    category_sales = (
        filtered_df.groupby("Category")["Sales_INR"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(
        category_sales,
        color="#A855F7",
        horizontal=True
    )

with chart_col2:
    st.markdown("### Sales by Region")

    region_sales = (
        filtered_df.groupby("Region")["Sales_INR"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(
        region_sales,
        color="#14B8A6"
    )

# Profit Analysis
st.markdown("## Profit Analysis")

profit_by_category = (
    filtered_df.groupby("Category")["Profit_INR"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(
    profit_by_category,
    color="#F97316"
)

# Display Dataset
st.markdown("## Sales Dataset")

st.dataframe(filtered_df, use_container_width=True)

st.caption(
    f"Showing {len(filtered_df):,} records out of {len(df):,} total records."
)

# GenAI Data Analyst - Ask Questions
st.markdown("---")
st.markdown("""
<div style="
background:linear-gradient(135deg,#312E81,#7C3AED);
padding:20px;
border-radius:15px;
margin-bottom:15px;
">
<h2 style="color:white;">🤖 GenAI Data Analyst</h2>
<p style="color:#E0E7FF;">Ask questions and get AI-powered insights from your sales data.</p>
</div>
""", unsafe_allow_html=True)

user_question = st.text_input(
    "Ask a question about your sales data:"
)

if st.button("Give Answer"):
    if user_question:
        with st.spinner("AI is analyzing your data..."):
            try:
                import ollama

                summary = f"""
                Total Orders: {len(filtered_df)}
                Total Sales: ₹{filtered_df['Sales_INR'].sum():,.2f}
                Total Profit: ₹{filtered_df['Profit_INR'].sum():,.2f}
                Total Quantity: {filtered_df['Quantity'].sum()}

                Sales by Category:
                {filtered_df.groupby('Category')['Sales_INR'].sum().sort_values(ascending=False).to_string()}

                Sales by Region:
                {filtered_df.groupby('Region')['Sales_INR'].sum().sort_values(ascending=False).to_string()}

                Profit by Category:
                {filtered_df.groupby('Category')['Profit_INR'].sum().sort_values(ascending=False).to_string()}
                """
                highest_category = (
                    filtered_df.groupby("Category")["Sales_INR"]
                    .sum()
                    .idxmax()
                )

                response = ollama.chat(
                    model="llama3.2",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are an expert data analyst. Answer using the provided sales data. Do not invent numbers."
                        },
                        {
                            "role": "user",
                            "content": f"""
                Data:
                {summary}

                Highest Sales Category (calculated from dataset): {highest_category}

                Question: {user_question}

                Answer using the calculated data. Do not contradict the highest sales category.
                """
                        }
                    ]
                )

                st.markdown("### AI Answer")
                st.write(response["message"]["content"])

            except Exception as e:
                st.error(f"AI Error: {e}")
    else:
        st.warning("Please enter a question.")
    st.markdown("## 💡 AI Business Recommendations")
    if "show_recommendations" not in st.session_state:
        st.session_state.show_recommendations = False

    if st.button("Generate Business Recommendations"):
        st.session_state.show_recommendations = True

    if st.session_state.show_recommendations:
        with st.spinner("Generating business recommendations..."):
            category_sales = (
                filtered_df.groupby("Category")["Sales_INR"]
                .sum()
                .sort_values(ascending=False)
            )

            region_sales = (
                filtered_df.groupby("Region")["Sales_INR"]
                .sum()
                .sort_values(ascending=False)
            )

            st.write("### 📊 Business Performance")
            st.write(f"Top Category: {category_sales.index[0]}")
            st.write(f"Top Region: {region_sales.index[0]}")
            st.write(f"Lowest Category: {category_sales.index[-1]}")
            st.write(f"Lowest Region: {region_sales.index[-1]}")

        st.write("### 💡 AI Business Recommendations")

        recommendation_prompt = f"""
        You are a business analyst.
        Based on this sales data, provide 5 practical business recommendations.

        Top Category: {category_sales.index[0]}
        Top Region: {region_sales.index[0]}
        Lowest Category: {category_sales.index[-1]}
        Lowest Region: {region_sales.index[-1]}

        Give actionable recommendations in simple language.
        """

        ai_response = ollama.chat(
            model="llama3.2",
            messages=[
                {"role": "user", "content": recommendation_prompt}
            ]
        )

        st.write(ai_response["message"]["content"])

# Download filtered dataset
st.subheader("Download Your Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered CSV",
    data=csv_data,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)

# Generate PDF Report
def generate_pdf_report(title, content):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()

    elements = []
    elements.append(Paragraph(title, styles["Title"]))
    elements.append(Spacer(1, 20))
    elements.append(Paragraph("Business Analysis Report", styles["Heading2"]))
    elements.append(Spacer(1, 10))
    for line in content:
        elements.append(Paragraph(str(line), styles["BodyText"]))
        elements.append(Spacer(1, 10))

    doc.build(elements)
    buffer.seek(0)
    return buffer

# Download PDF Report

# Generate AI Business Insights
import ollama

ai_report = "AI insights could not be generated."

try:
    prompt = f"""
    Analyze this sales data and provide 4 short business insights.

    Total Sales: {filtered_df['Sales_INR'].sum():.2f}
    Total Profit: {filtered_df['Profit_INR'].sum():.2f}

    Sales by Category:
    {filtered_df.groupby('Category')['Sales_INR'].sum().to_string()}

    Sales by Region:
    {filtered_df.groupby('Region')['Sales_INR'].sum().to_string()}

    Give practical business recommendations.
    """

    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": prompt}]
    )

    ai_report = response["message"]["content"]

except Exception as e:
    ai_report = f"AI analysis unavailable: {e}"

pdf_content = [
    f"Total Orders: {len(filtered_df)}",
    f"Total Sales: Rs. {filtered_df['Sales_INR'].sum():,.2f}",
    f"Total Profit: Rs. {filtered_df['Profit_INR'].sum():,.2f}",
    f"Total Quantity: {filtered_df['Quantity'].sum()}",
    f"Total Customers: {filtered_df['Customer_ID'].nunique()}",
    "",
    "AI-POWERED BUSINESS INSIGHTS:",
    ai_report

]

pdf_buffer = generate_pdf_report(
    "GenAI Data Analyst - Sales Report",
    pdf_content
)

st.download_button(
    label="Download PDF Report",
    data=pdf_buffer,
    file_name="GenAI_Sales_Report.pdf",
    mime="application/pdf"
)