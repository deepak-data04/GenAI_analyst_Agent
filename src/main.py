
import pandas as pd
import numpy as np
import ollama

print("================================")
print(" GENAI DATA ANALYST AGENT")
print("================================")

print("Project setup successful!")

print("Pandas Version:", pd.__version__)
print("NumPy Version:", np.__version__)

print("All systems ready!")


# GENAI INTEGRATION

from pathlib import Path

# Load Sales Dataset
project_path = Path(__file__).resolve().parent.parent
data_path = project_path / "data"

csv_files = list(data_path.glob("*.csv"))

if not csv_files:
    print("Dataset not found!")
    raise FileNotFoundError("CSV dataset missing in data folder")

df = pd.read_csv(csv_files[0])

print("\nDataset connected successfully!")

# Generate Business Summary
total_sales = df["Sales_INR"].sum()
total_profit = df["Profit_INR"].sum()
total_orders = len(df)

category_sales = df.groupby("Category")["Sales_INR"].sum()
region_sales = df.groupby("Region")["Sales_INR"].sum()

business_summary = f"""
Total Orders: {total_orders}
Total Sales: Rs.{total_sales:.2f}
Total Profit: Rs.{total_profit:.2f}

Sales by Category:
{category_sales.to_string()}

Sales by Region:
{region_sales.to_string()}
"""

# Ask Llama 3.2
print("\n===== GENAI BUSINESS INSIGHTS =====")

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": "You are an expert Data Analyst. Analyse the sales data and provide clear business insights."
        },
        {
            "role": "user",
            "content": f"Analyse this sales dataset and provide 5 important business insights:\n{business_summary}"
        }
    ]
)

print(response["message"]["content"])

# Save GenAI Business Insights

insights = response["message"]["content"]

report_path = Path(__file__).resolve().parent.parent / "reports" / "business_insights.txt"

with open(report_path, "w", encoding="utf-8") as file:
    file.write(insights)

print("\nBusiness insights report saved successfully!")

