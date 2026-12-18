from pathlib import Path
import pandas as pd

file_path = "../data/GenAI_Analyst_Agent_Sales_Dataset.csv"

df = pd.read_csv(file_path)

print("DATASET LOADED SUCCESSFULLY!")
print("-" * 40)

print("Rows and Columns:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
print(df.info())


print("\n========== DATA QUALITY REPORT ==========")

print("\n1. Missing Values:")
print(df.isnull().sum())

print("\n2. Duplicate Records:")
print(df.duplicated().sum())

print("\n3. Data Types:")
print(df.dtypes)

print("\n4. Statistical Summary:")
print(df.describe())

print("\n========== ANALYSIS COMPLETED ==========")


# Convert Order_Date to datetime
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

print("\nDATE CONVERSION SUCCESSFUL!")
print(df['Order_Date'].dtype)


print("\n===== BUSINESS ANALYSIS =====")

print("Total Orders:", df['Order_ID'].nunique())
print("Total Sales:", df['Sales_INR'].sum())
print("Total Profit:", df['Profit_INR'].sum())
print("Total Quantity:", df['Quantity'].sum())
print("Total Customers:", df['Customer_ID'].nunique())

print("\nSales by Category:")
print(df.groupby('Category')['Sales_INR'].sum())

print("\nSales by Region:")
print(df.groupby('Region')['Sales_INR'].sum())


import matplotlib.pyplot as plt

# Sales by Category
category_sales = df.groupby('Category')['Sales_INR'].sum()

plt.figure(figsize=(10, 5))
category_sales.plot(kind='bar')
plt.title('Sales by Category')
plt.xlabel('Category')
plt.ylabel('Sales (INR)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('../reports/sales_by_category.png')
plt.show()


# Sales by Region Chart

region_sales = df.groupby('Region')['Sales_INR'].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind='bar', color='green')

plt.title('Sales by Region')
plt.xlabel('Region')
plt.ylabel('Sales (INR)')
plt.xticks(rotation=0)
plt.tight_layout()

report_path = Path(__file__).resolve().parent.parent / "reports"
report_path.mkdir(parents=True, exist_ok=True)
plt.savefig(report_path / "sales_by_region.png")
plt.show()
