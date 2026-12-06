
# Maycee Retail – Financial & Business Performance Analytics

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Database-blue?style=flat-square)
![Excel](https://img.shields.io/badge/Excel-217346?style=flat-square)
![Power Query](https://img.shields.io/badge/Power_Query-217346?style=flat-square)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat-square&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Financial_Analytics-orange?style=flat-square)
![Dataset](https://img.shields.io/badge/Dataset-Synthetic-lightgrey?style=flat-square)

**Developed by Reza Ghorbani**

[GitHub](https://github.com/Reza9271) |
[LinkedIn](https://www.linkedin.com/in/reza-ghorbani-9271rg/)

---

## Project Overview

This project is an end-to-end Financial and Business Performance Analytics solution built using a synthetic retail dataset.

The objective is to transform raw retail data into actionable financial insights through data engineering, SQL analysis, Python-based data validation, Excel analytics, and interactive Power BI dashboards.

The project covers the complete analytical workflow, from raw data inspection and database preparation to financial reporting, performance analysis, and business intelligence visualization.

The solution integrates Python, MySQL, SQL, Microsoft Excel, Power Query, Power BI, and DAX within a single analytical framework.

> **Data Disclaimer:** Maycee Retail is a synthetic dataset. All business entities, transactions, financial figures, and analytical results are illustrative and do not represent the actual performance of a real company.

---

## Dashboard Preview

### Excel Executive Financial Dashboard

![Excel Executive Dashboard](screenshots/excel_executive_dashboard1.webp)

### Power BI Interactive Financial Dashboard

![Power BI Interactive Dashboard](screenshots/powerbi_interactive_dashboard.webp)

Additional screenshots and detailed analytical reports are presented in the Dashboard Gallery section below.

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
- How do changes in revenue and COGS affect profitability?
- Which financial trends require further management attention?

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

| Attribute | Details |
|---|---|
| Dataset Type | Synthetic retail data |
| Sales Period | 2017–2019 |
| Source Format | Parquet |
| Source Tables | 13 |
| Transaction Records | 164,968 |
| Transaction Item Records | 420,016 |
| Return Records | 8,762 |
| Customer Records | 3,157 |
| Product Records | 342 |
| Sales Channels | 3 |

The raw dataset is excluded from this repository and can be downloaded directly from the original dataset provider.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data profiling, validation, automation and quality checks |
| Pandas | Data manipulation and financial validation |
| PyArrow | Parquet data processing and inspection |
| Matplotlib | Data quality visualization |
| OpenPyXL | Automated Excel reporting |
| MySQL | Database management and financial analysis |
| SQL | Data extraction, transformation and analytical queries |
| Microsoft Excel | Financial analysis and management reporting |
| Power Query | Data preparation and transformation |
| Power BI | Interactive dashboards and business intelligence |
| DAX | Financial KPIs, advanced calculations and time intelligence |
| Visual Studio Code | Development environment |
| Git | Version control |
| GitHub | Project documentation and portfolio publication |

---

## Project Architecture

```mermaid
flowchart TD
    A[Raw Parquet Dataset] --> B[Python Data Inspection]
    B --> C[Data Quality and Validation]
    C --> D[MySQL Relational Database]
    D --> E[SQL Financial Analysis]
    E --> F[Excel Financial Reporting]
    E --> G[Power Query Transformation]
    G --> H[Dimensional Data Model]
    H --> I[DAX Financial Measures]
    I --> J[Power BI Interactive Dashboards]
    F --> K[Business and Financial Insights]
    J --> K
```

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
- Customer data quality investigation
- Source data type profiling
- Unknown customer analysis

### 2. MySQL Database Development

- Relational database design
- Database and table creation
- Primary and foreign key implementation
- Data type selection
- Python-based Parquet-to-MySQL import
- Batch data insertion
- Transaction management
- Rollback handling
- Duplicate import prevention
- Source and destination validation

The database was developed using the `financial_analytics` schema.

### 3. SQL Financial Analysis

Financial and business analysis using MySQL, including:

- Annual and monthly financial performance
- Revenue growth (YoY and MoM)
- Discount analysis
- Gross profit and profitability analysis
- Product and category performance
- Brand performance
- Customer analysis
- Regional and store performance
- Sales channel analysis
- Seasonal sales analysis
- Product ranking and Pareto analysis
- Return and refund analysis

SQL techniques applied throughout the project include:

- JOIN operations
- Aggregate functions
- GROUP BY and HAVING
- Common Table Expressions (CTEs)
- Subqueries
- CASE expressions
- Window functions
- Ranking functions
- Date-based aggregations
- Financial ratio calculations

[Explore SQL Scripts](sql/)

### 4. Advanced Excel Analysis

Financial reporting and analysis using Microsoft Excel.

The Excel solution includes:

- Executive financial dashboard
- Financial KPI reporting
- Financial statement development
- Annual financial performance analysis
- Sales channel analysis
- Store performance ranking
- Year-over-year variance analysis
- Return and refund analysis
- What-if analysis
- Scenario Manager
- Gross profit margin sensitivity analysis
- Power Query data preparation

[Download Excel Workbook](excel/Maycee_Retail_final.xlsx)

### 5. Power BI Data Modeling

Implementation of a dimensional analytical architecture using fact and dimension tables.

Main fact tables:

- Fact_Sales
- Fact_Returns
- Fact_Budget

Main dimension tables:

- Dim_Date
- Dim_Product
- Dim_Customer
- Dim_Store
- Dim_Channel
- Dim_Promotion

The model supports:

- One-to-many relationships
- Shared dimensions
- Cross-dimensional filtering
- Dedicated date dimension
- Centralized DAX measures
- Financial reporting
- Actual vs Budget analysis
- Time intelligence calculations

### 6. Advanced DAX & Financial Analytics

Implementation of financial measures and advanced calculations:

- Total Revenue
- Net Sales
- Gross Sales
- Total Discounts
- Total COGS
- Gross Profit
- Gross Profit Margin
- Total Refunds
- Refund Rate
- Total Units Sold
- Total Transactions
- Average Order Value
- Budget Variance
- Budget Variance Percentage
- Budget Achievement
- Revenue MTD, QTD and YTD
- Previous Month Revenue
- Previous Year Revenue
- Month-over-Month Growth
- Year-over-Year Growth
- Rolling 12-Month Revenue
- Dynamic Top N calculations
- Ranking and Pareto calculations
- Guest customer revenue
- Customer revenue concentration

---

## Power BI Dashboard

The final Power BI solution contains eight analytical pages:

| Page | Purpose |
|---|---|
| Model_Validation | Data model and financial validation |
| Time_Validation | Time intelligence validation |
| Budget_Validation | Actual vs Budget analysis |
| Financial_Statement | Financial statement and profitability analysis |
| Ranking_Validation | Product, store and customer rankings |
| Interactive_Analysis | Dynamic financial analysis |
| Product_Details | Product and regional performance |
| Tooltip_Financial | Financial KPI tooltips |

### Dashboard Features

- Interactive financial KPI cards
- Dynamic financial metric selection
- Dynamic dimension selection
- Field parameters
- Year and sales channel filters
- Actual vs Budget analysis
- Product and regional performance analysis
- Ranking and Top N analysis
- Drill-through functionality
- Financial report tooltips
- Bookmarks
- Reset filter functionality
- Page navigation
- Synchronized slicers
- Time intelligence calculations

[Download Power BI Report](power_bi/Maycee_Retail_Financial_Analytics_Final.pbix)

---

## Key Financial Results

The following results are based on the synthetic dataset and the project's financial definitions.

### Overall Financial Performance – 2017–2019

| Financial KPI | Result |
|---|---:|
| Gross Sales | 128,531,929.99 |
| Total Discounts | 7,823,833.31 |
| Total Revenue | 120,708,096.68 |
| Total Refunds | 1,657,952.83 |
| Net Sales | 119,050,143.85 |
| COGS (Before Returns Adjustment) | 50,855,073.01 |
| Gross Profit (Before Returns Adjustment) | 69,853,023.67 |
| Gross Profit Margin | 57.87% |
| Total Transactions | 164,968 |
| Total Units Sold | 1,258,088 |
| Average Order Value | 731.71 |
| Discount Rate | 6.09% |
| Refund Rate | 1.37% |
| Return Records | 8,762 |
| Returned Units | 17,413 |
| Unit Return Rate | 1.38% |

### Financial Definitions

- Gross Sales: Sales value before discounts.
- Revenue: Gross sales after discounts, before refunds.
- Net Sales: Revenue minus refunds.
- Gross Profit: Revenue minus COGS, before returns adjustment.
- Gross Profit Margin: Gross profit divided by revenue.
- Average Order Value: Revenue divided by total transactions.
- Discount Rate: Total discounts divided by gross sales.
- Refund Rate: Total refunds divided by revenue.

Financial amounts are expressed in the dataset's monetary units. The original dataset currency has not been independently verified.

### Annual Financial Performance

| Metric | 2017 | 2018 | 2019 |
|---|---:|---:|---:|
| Revenue | 32.67M | 39.72M | 48.31M |
| Net Sales | 32.24M | 39.17M | 47.65M |
| Gross Profit (Pre-Returns) | 19.45M | 22.95M | 27.45M |
| Gross Profit Margin | 59.53% | 57.77% | 56.83% |
| Transactions | 41,849 | 54,994 | 68,125 |
| Average Order Value | 780.77 | 722.35 | 709.12 |
| Discount Rate | 2.09% | 6.14% | 8.57% |

### Year-over-Year Performance

| Metric | 2018 vs 2017 | 2019 vs 2018 |
|---|---:|---:|
| Revenue Growth | 21.58% | 21.61% |
| Net Sales Growth | 21.50% | 21.65% |
| Gross Profit Growth | 17.97% | 19.63% |
| Transaction Growth | 31.41% | 23.88% |
| AOV Growth | -7.48% | -1.83% |

These results represent the full dataset. Filtered dashboard views may display different financial values.

---

## Key Business Insights

### 1. Revenue Growth

Revenue increased from approximately 32.67 million in 2017 to 48.31 million in 2019.

Revenue growth exceeded 21% in both 2018 and 2019, demonstrating consistent growth within the synthetic retail scenario.

### 2. Profitability Pressure

Despite increasing revenue and gross profit, gross profit margin declined from 59.53% in 2017 to 56.83% in 2019.

This represents a decline of 2.70 percentage points.

The results highlight the importance of monitoring profitability alongside revenue growth.

### 3. Increasing Discount Intensity

The discount rate increased from 2.09% in 2017 to 8.57% in 2019.

Increasing discount intensity may contribute to margin pressure, although the analysis does not independently establish a causal relationship.

### 4. Transaction Growth and Average Order Value

Transaction volume increased significantly between 2017 and 2019.

However, average order value decreased from 780.77 to 709.12.

This suggests that revenue growth was supported primarily by increasing transaction volume rather than increasing average customer spending.

### 5. Sales Channel Performance

| Sales Channel | Revenue | Revenue Share |
|---|---:|---:|
| In Store | 100.72M | 83.44% |
| Online | 14.74M | 12.21% |
| Click & Collect | 5.25M | 4.35% |

Physical stores represented the largest revenue source within the synthetic business scenario.

### 6. Guest Customer Analysis

Approximately 20.33% of transactions were associated with an unidentified customer.

| Metric | Result |
|---|---:|
| Unknown Customer Transactions | 33,532 |
| Transaction Share | 20.33% |
| Unknown Customer Revenue | 24.22M |
| Revenue Share | 20.07% |

Guest customers were analyzed separately to support more meaningful customer concentration reporting.

### 7. Product Revenue Concentration

Product ranking and Pareto analysis were used to evaluate revenue concentration.

- Approximately 20% of products generate 57.36% of revenue.
- Approximately 135 products are required to reach 80% of total product revenue.

The traditional 80/20 Pareto relationship does not exactly describe the revenue distribution in this dataset.

### 8. Returns and Refunds

Total refunds amounted to approximately 1.66 million, equivalent to 1.37% of total revenue.

Returns analysis supports monitoring product performance, financial exposure, and refund-related revenue adjustments.

### Potential Management Actions

- Review discount and promotional strategies.
- Monitor gross profit margins alongside revenue growth.
- Investigate declining average order value.
- Evaluate opportunities to improve online channel performance.
- Monitor product and regional return rates.
- Investigate budget variances by sales channel.
- Improve customer identification where appropriate.

These recommendations are illustrative and based on synthetic business data.

---

## Actual vs Budget Analysis

A synthetic budget was developed specifically for the 2019 financial planning exercise.

Budget figures were created for this portfolio project and are not included in the original dataset.

### 2019 Overall Budget Performance

| Metric | Result |
|---|---:|
| Actual Revenue | 48,308,752.66 |
| Budget Revenue | 48,560,000.00 |
| Budget Variance | -251,247.34 |
| Budget Variance Percentage | -0.52% |
| Budget Achievement | 99.48% |
| Budget Status | Below Budget |

### Sales Channel Budget Performance

| Channel | Actual Revenue | Budget Revenue | Variance |
|---|---:|---:|---:|
| In Store | 38,966,818.71 | 39,500,000.00 | -1.35% |
| Online | 6,958,760.23 | 6,730,000.00 | +3.40% |
| Click & Collect | 2,383,173.72 | 2,330,000.00 | +2.28% |

Key findings:

- Online sales exceeded budget.
- Click & Collect exceeded budget.
- In-store sales remained below budget.
- Overall revenue achieved 99.48% of the annual budget.

The analysis includes monthly, annual, channel-level and year-to-date budget comparisons.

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

### Transaction Reconciliation Results

| Validation Metric | Result |
|---|---:|
| Total Transactions | 164,968 |
| Matched Transactions | 164,968 |
| Mismatched Transactions | 0 |
| Reconciliation Rate | 100% |
| Transaction-Level Revenue | 120,708,096.68 |
| Aggregated Item-Level Revenue | 120,708,096.68 |

The recorded reconciliation results demonstrate consistency between transaction-level revenue and aggregated item-level sales for the analyzed dataset.

### Validation Reports

Selected reports are available in:

- [Data Understanding Reports](reports/data_understanding/)
- [Database Design Reports](reports/database_design/)
- [Transaction Reconciliation Summary](reports/data_understanding/transaction_reconciliation_summary.csv)
- [Financial Validation Summary](reports/data_understanding/item_financial_validation_summary_v2.csv)
- [MySQL Import Summary](reports/database_design/mysql_import_summary.csv)

Detailed record-level anomaly files and raw datasets have been excluded from the repository.

---

## Dashboard Gallery

The following screenshots showcase the Excel financial reporting, Power BI dashboards, financial analysis, and dimensional data modeling developed throughout the project.

### Excel – Executive Financial Dashboard

Interactive financial KPIs, sales channel analysis, annual trends, profitability analysis, and store performance.

![Executive Dashboard](screenshots/excel_executive_dashboard1.webp)

![Annual Financial Trends](screenshots/excel_executive_dashboard2.webp)

![Revenue Distribution and Profit Margin](screenshots/excel_executive_dashboard3.webp)

![Year-over-Year Growth and Store Ranking](screenshots/excel_executive_dashboard4.webp)

### Excel – Financial Statement

Annual financial reporting covering gross sales, discounts, revenue, refunds, net sales, COGS, gross profit, and financial performance indicators.

COGS and gross profit are presented before returns adjustment.

![Excel Financial Statement](screenshots/excel_financial_statement.webp)

### Excel – What-if & Sensitivity Analysis

Financial scenario modeling using best-case, base-case, and worst-case assumptions.

The analysis evaluates the impact of revenue growth and changes in COGS on gross profit and gross profit margin.

![Financial Scenario Analysis](screenshots/excel_what_if_analysis.webp)

---

### Power BI – Interactive Financial Dashboard

Dynamic financial metric selection, field parameters, interactive slicers, bookmarks, and multidimensional financial performance analysis.

![Interactive Dashboard](screenshots/powerbi_interactive_dashboard.webp)

### Power BI – Actual vs Budget Analysis

Annual, monthly, channel-level and year-to-date budget performance, including variance calculations and budget achievement.

![Annual and Channel Budget](screenshots/powerbi_budget_analysis.png)

![Monthly and YTD Budget](screenshots/powerbi_budget_analysis2.png)

### Power BI – Financial Statement & Performance Comparison

Dynamic financial reporting, historical comparisons, prior-year calculations, financial variances and year-over-year performance analysis.

![Power BI Financial Statement](screenshots/powerbi_financial_statement1.png)

![Financial Performance Comparison](screenshots/powerbi_financial_statement2.png)

### Power BI – Ranking & Customer Concentration

Dynamic Top N product rankings, store performance, guest customer revenue and customer concentration.

![Product and Store Ranking](screenshots/powerbi_pareto_analysis1.png)

![Dynamic Top N Analysis](screenshots/powerbi_pareto_analysis2.png)

### Power BI – Product Performance & Drill-through

Detailed product-level financial performance, regional profitability, monthly revenue trends, refund metrics, and sales channel distribution.

![Product Performance Details](screenshots/powerbi_product_details1.png)

![Product Revenue Trends](screenshots/powerbi_product_details2.png)

---

## Power BI Data Model

The dimensional data model integrates sales, returns, and budget fact tables with shared business dimensions.

The model supports financial analysis, time intelligence, cross-dimensional filtering, budget comparisons, and reusable DAX measures.

### Budget and Dimension Relationships

![Data Model - Budget and Dimensions](screenshots/powerbi_data_model1.webp)

### Sales and Returns Fact Tables

![Data Model - Sales and Returns](screenshots/powerbi_data_model2.webp)

### Product, Store and Customer Relationships

![Data Model - Relationships](screenshots/powerbi_data_model3.webp)

---

## Repository Structure

```text
Maycee-Retail-Financial-Analytics/
│
├── excel/
│   └── Maycee_Retail_final.xlsx
│
├── power_bi/
│   └── Maycee_Retail_Financial_Analytics_Final.pbix
│
├── python/
│   ├── Data inspection scripts
│   ├── Data quality validation scripts
│   ├── Financial reconciliation scripts
│   ├── MySQL import scripts
│   └── Automated reporting scripts
│
├── sql/
│   ├── Database creation scripts
│   ├── Table creation scripts
│   ├── Financial analysis scripts
│   └── Validation scripts
│
├── reports/
│   ├── data_understanding/
│   └── database_design/
│
├── screenshots/
│   ├── Excel dashboard screenshots
│   ├── Power BI dashboard screenshots
│   └── Data model screenshots
│
├── README.md
└── .gitignore
```

The local `01_data/` directory contains the original dataset and generated data files. This directory is excluded from GitHub through `.gitignore`.

---

## Reproducibility

### Prerequisites

- Python
- MySQL Server
- Microsoft Excel
- Power BI Desktop
- Git
- Visual Studio Code (optional)

### Python Dependencies

Install the required Python libraries:

```bash
pip install pandas pyarrow mysql-connector-python pymysql sqlparse openpyxl matplotlib
```

### Reproducing the Analytical Workflow

1. Clone the repository:

```bash
git clone https://github.com/Reza9271/Maycee-Retail-Financial-Analytics.git
```

2. Download the original dataset from Hugging Face.

3. Place the Parquet files in the local project directory:

```text
01_data/raw/maycee-retail-dataset/data/
```

4. Adjust local file paths in Python scripts where required.

5. Create the MySQL database and tables using:

- `sql/01_create_database.sql`
- `sql/02_create_tables.sql`

6. Configure the local MySQL connection.

7. Run the Python import script:

```bash
python python/import_parquet_to_mysql.py
```

The import script is intended for an empty database schema and includes duplicate import prevention.

8. Run the Python and SQL validation scripts.

9. Execute the financial and business analysis SQL queries.

10. Open the Excel analysis workbook.

11. Open the Power BI report.

12. Configure the required Power Query and database connections before refreshing the reports.

The SQL scripts are designed for the `financial_analytics` database.

Database passwords are requested interactively by the relevant Python scripts and should not be stored in public source code.

---

## Limitations

- The dataset is synthetic and does not represent actual commercial transactions.
- The sales history covers 2017–2019.
- Some transactions do not have an identified customer.
- The original dataset does not include budget figures; the 2019 budget was created for analytical demonstration.
- Financial results depend on the definitions and assumptions used in the analytical model.
- COGS and gross profit are calculated before returns adjustment.
- The financial statement focuses on revenue and gross profitability and does not represent a complete corporate income statement.
- The original dataset currency has not been independently verified. Currency symbols used in some visualizations are for presentation purposes.
- Some Python scripts use local project paths and may require configuration when executed on another computer.
- Certain validation scripts were developed for the original dataset structure and may require additional checks for other datasets.
- Power BI performance results depend on hardware, software configuration, data volume, and report complexity.
- Dashboard screenshots may contain different filter selections and therefore display different financial results.

---

## Dataset Attribution

The source dataset is provided by SDataPro through Hugging Face.

**Dataset:** Maycee Retail Dataset

**Source:** [Hugging Face – Maycee Retail Dataset](https://huggingface.co/datasets/SDataPro/maycee-retail-dataset)

**Dataset License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

The dataset was inspected, validated, imported into MySQL, transformed, and analyzed for financial reporting and business intelligence purposes.

The original dataset attribution and licensing terms should be preserved when redistributing or using the source data.

The dataset license applies to the source dataset and does not automatically define a software license for the project code.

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

**Technical Skills:**

Python | SQL | MySQL | Microsoft Excel | Power Query | Power BI | DAX | Git

**Connect with me:**

- **GitHub:** [Reza9271](https://github.com/Reza9271)
- **LinkedIn:** [Reza Ghorbani](https://www.linkedin.com/in/reza-ghorbani-9271rg/)

---

*This project was developed for educational, analytical, and professional portfolio purposes using synthetic retail data.*
