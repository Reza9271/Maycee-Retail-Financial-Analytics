# Maycee Retail – Financial & Business Performance Analytics

## Project Overview

This project is an end-to-end Financial and Business Performance Analytics solution built using a synthetic retail dataset.

The objective is to transform raw retail data into actionable financial insights through data engineering, SQL analysis, Python-based data validation, Excel analytics, and interactive Power BI dashboards.

The project covers the complete analytical workflow, from raw data inspection and database preparation to financial reporting, performance analysis, and business intelligence visualization.

> **Data Disclaimer:** Maycee Retail is a synthetic dataset. All business entities, transactions, financial figures, and analytical results are illustrative and do not represent a real company.

---

## Business Objectives

The project aims to answer key financial and business questions:

- How is revenue performing across different periods?
- What are the main drivers of gross profit and profitability?
- How do discounts affect revenue and profit margins?
- Which products, categories, brands, and stores generate the highest revenue?
- How do sales channels perform against budget?
- What is the financial impact of product returns?
- How concentrated is revenue among top-performing products and customers?
- How does actual financial performance compare with budget?

---

## Dataset

**Source:** [Maycee Retail Dataset – Hugging Face](https://huggingface.co/datasets/SDataPro/maycee-retail-dataset)

The dataset contains 13 interconnected tables stored in Parquet format.

| Table | Description |
|---|---|
| Brands | Brand information |
| Categories | Product categories |
| Customers | Customer information |
| Date_Dim | Calendar and time dimensions |
| Districts | Geographic districts |
| Items | Transaction-level product details |
| Products | Product information |
| Promotions | Promotional activities |
| Regions | Regional information |
| Returns | Product return records |
| Stores | Store information |
| Suppliers | Supplier information |
| Transactions | Transaction-level sales records |

### Dataset Scope

- Sales period: 2017–2019
- Transaction records: 164,968
- Transaction item records: 420,016
- Return records: 8,762
- Customer records: 3,157
- Product records: 342

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data profiling, validation and quality checks |
| MySQL | Database management and financial analysis |
| SQL | Data extraction, transformation and analytical queries |
| Microsoft Excel | Financial analysis and reporting |
| Power Query | Data preparation and transformation |
| Power BI | Interactive dashboards and business intelligence |
| DAX | Financial KPIs and advanced time intelligence |

---

## Project Workflow

### 1. Data Preparation & Quality Assessment

- Parquet data inspection
- Data structure and schema analysis
- Missing value assessment
- Duplicate record detection
- Primary key and foreign key validation
- Referential integrity checks
- Financial consistency checks
- Transaction-level reconciliation

### 2. SQL Financial Analysis

Financial and business analysis using MySQL, including:

- Annual and monthly financial performance
- Revenue growth (YoY and MoM)
- Discount analysis
- Gross profit and profitability analysis
- Product and category performance
- Brand performance
- Customer analysis
- Seasonal sales analysis
- Product ranking and Pareto analysis
- Return and refund analysis

### 3. Advanced Excel Analysis

Financial reporting and analysis using Excel, including financial calculations, reporting structures, and analytical summaries.

### 4. Power BI Data Modeling

Implementation of a Star Schema architecture using fact and dimension tables.

Main fact tables:
- Fact_Sales
- Fact_Returns
- Fact_Budget

Main dimensions include:
- Dim_Date
- Dim_Product
- Dim_Customer
- Dim_Store
- Dim_Channel
- Dim_Promotion

### 5. Advanced DAX & Financial Analytics

Implementation of financial measures and advanced calculations:

- Total Revenue
- Net Sales
- Gross Profit
- Gross Profit Margin
- Total Refunds
- Refund Rate
- Budget Variance
- Budget Achievement
- Revenue MTD, QTD and YTD
- Previous Month Revenue
- Month-over-Month Growth
- Year-over-Year Growth
- Rolling 12-Month Revenue
- Ranking and Pareto calculations

---

## Power BI Dashboard

The final Power BI solution contains eight analytical pages:

| Page | Purpose |
|---|---|
| Model_Validation | Data model and financial validation |
| Time_Validation | Time intelligence validation |
| Budget_Validation | Actual vs Budget analysis |
| Financial_Statement | Financial statement and P&L analysis |
| Ranking_Validation | Product, store and customer rankings |
| Interactive_Analysis | Dynamic financial analysis |
| Product_Details | Product and regional performance |
| Tooltip_Financial | Financial KPI tooltips |

### Dashboard Features

- Interactive financial KPI cards
- Dynamic financial metric selection
- Dynamic dimension selection
- Year and sales channel filters
- Actual vs Budget analysis
- Product and regional performance analysis
- Ranking and Top N analysis
- Drill-through functionality
- Financial tooltips
- Time intelligence calculations

---

## Key Financial Results

The following results are based on the synthetic dataset and the project's financial definitions.

| Financial KPI | Result |
|---|---:|
| Total Revenue | $120.71M |
| Net Sales | $119.05M |
| Gross Profit | $69.85M |
| Gross Profit Margin | 57.87% |
| Total Refunds | $1.66M |
| Total Transactions | 164,968 |
| Average Order Value | $731.71 |

### Additional Business Findings

- Approximately 20.33% of transactions have an unidentified customer.
- Online and Click & Collect channels exceeded their 2019 budget targets.
- In-store sales were slightly below budget.
- Product ranking and Pareto analysis were used to evaluate revenue concentration.

---

## Data Quality & Validation

The project includes dedicated validation procedures to improve analytical reliability:

- Transaction-level revenue reconciliation
- Item-level financial consistency checks
- Fact and dimension relationship validation
- Date coverage validation
- Financial KPI cross-checks
- Budget and actual reconciliation
- Time intelligence validation
- Interactive report testing
- Power BI performance assessment

---

## Repository Structure

```text
Financial_Analytics_Project/
│
├── 01_data/
│
├── excel/
│   └── Maycee_Retail_final.xlsx
│
├── power_bi/
│   └── Maycee_Retail_Financial_Analytics_Final.pbix
│
├── python/
│   └── Python validation scripts
│
├── sql/
│   └── SQL analytical scripts
│
├── reports/
│   ├── data_understanding/
│   └── database_design/
│
├── README.md
└── .gitignore
```

---

## Reproducibility

To reproduce the analytical workflow:

1. Download the source dataset from Hugging Face.
2. Load the Parquet tables into the MySQL database.
3. Execute the SQL scripts for financial and business analysis.
4. Run the Python scripts for data quality assessment and validation.
5. Open the Excel analysis workbook.
6. Open the Power BI report and configure the required data connections.

The SQL scripts are designed for the `financial_analytics` database.

---

## Limitations

- The dataset is synthetic and does not represent actual commercial transactions.
- The sales history covers 2017–2019.
- Some transactions do not have an identified customer.
- Financial results depend on the definitions and assumptions used in the analytical model.

---

## Dataset Attribution

The source dataset is provided by SDataPro through Hugging Face.

Dataset source: https://huggingface.co/datasets/SDataPro/maycee-retail-dataset

The dataset is identified as synthetic. Its source attribution and licensing terms should be preserved when redistributing or using the data.

---

## Author

**Reza Ghorbani**

Developed this end-to-end Financial & Business Performance Analytics portfolio project to demonstrate practical skills in financial reporting, data analysis, database management, data modeling, and business intelligence.

**Areas of Interest:**
- Financial Data Analytics
- Business Intelligence
- Financial Reporting & Performance Analysis
- Data Modeling & Visualization
- Data Automation

**Technical Skills:** Python | SQL | MySQL | Excel | Power Query | Power BI | DAX

**GitHub:** [Reza9271](https://github.com/Reza9271)
