
# GenAI Data Analyst Agent

An AI-powered Data Analytics application that combines Python, SQL, Streamlit, and Generative AI to analyze sales data and generate meaningful business insights.

## Project Overview

The GenAI Data Analyst Agent helps users explore sales data, monitor business performance, generate AI-powered insights, and understand sales trends through an interactive dashboard.

## Key Features

- **Data Loading:** Loads and processes sales datasets using Pandas.
- **Data Cleaning:** Checks missing values, duplicate records, and data quality.
- **Interactive Dashboard:** Displays sales and business performance using Streamlit.
- **KPI Analysis:** Shows Total Sales, Total Profit, Total Quantity, and Total Customers.
- **Interactive Filters:** Filters data by Region and Category.
- **Data Visualization:** Displays sales by category, sales by region, and profit analysis.
- **SQL-Based Analysis:** Performs sales analysis using SQL queries.
- **GenAI Question Answering:** Uses Ollama with Llama 3.2 to answer questions about sales data.
- **AI Business Recommendations:** Generates practical business recommendations.
- **PDF Report Generation:** Creates downloadable PDF reports with KPIs and AI-powered insights.
- **CSV Download:** Allows users to download filtered sales data.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- SQL
- SQLite
- MySQL
- Ollama
- Llama 3.2
- ReportLab

## Project Structure

```text
GenAI_Analyst_Agent/
│
├── data/
│   └── GenAI_Analyst_Agent_Sales_Dataset.csv
│
├── src/
│   └── app.py
│
├── notebooks/
│
├── reports/
│
├── visualizations/
│
├── sales_data.db
│
├── business_insights.txt
├── README.md
└── requirements.txt
```

## Dataset Information

- Total Records: 600
- Total Columns: 19
- Total Customers: 174
- Missing Values: 0
- Duplicate Records: 0

## Key Business Metrics

| Metric | Value |
|---|---:|
| Total Sales | ₹10,507,355.85 |
| Total Profit | ₹2,397,580.43 |
| Total Quantity | 1,329 |
| Total Customers | 174 |

*These are the overall dataset metrics before applying interactive filters.*

## AI Integration

This project uses **Ollama with Llama 3.2** to provide local Generative AI capabilities.

The AI component helps users:
- Ask questions about sales performance.
- Understand business trends.
- Generate business insights.
- Receive actionable recommendations.

The project uses a locally running LLM instead of a paid OpenAI API.

## Database Integration

The project includes SQL-based sales analysis and database integration.

Database technologies explored:
- SQLite
- MySQL

SQL queries are used to analyze regional sales, profit, and business performance.

## How to Run the Project

### 1. Clone or Download the Project

Download the project and open it in PyCharm.

### 2. Install Required Libraries

Open the terminal in the project directory and run:

```bash
pip install -r requirements.txt
```

### 3. Install Ollama

Install Ollama and download the Llama 3.2 model:

```bash
ollama pull llama3.2
```

### 4. Start Ollama

```bash
ollama serve
```

If Ollama is already running, continue to the next step.

### 5. Run the Streamlit Application

From the project root directory, run:

```bash
streamlit run src/app.py
```

### 6. Open the Dashboard

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## Future Enhancements

- Advanced Text-to-SQL capabilities.
- Improved AI agent workflow.
- More interactive business visualizations.
- Advanced predictive analytics.
- Enhanced database integration.

## Author

B.Tech – Computer Science and Business Systems

## Project

GenAI Data Analyst Agent – AI-Powered Sales Analytics
