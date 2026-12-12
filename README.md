<div align="center">

# E-Commerce Sales & Profitability Analytics

**End-to-End Data Analytics & Business Intelligence Project**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logoColor=white)
![Parquet](https://img.shields.io/badge/Apache_Parquet-50ABF1?style=for-the-badge&logoColor=white)

An end-to-end analytics solution transforming historical retail transactions into actionable business insights across sales, products, customers, geographic markets, and estimated profitability.

[![Live Dashboard](https://img.shields.io/badge/Launch_Live_Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://akshay-ecommerce-analytics.streamlit.app/)
[![Portfolio](https://img.shields.io/badge/View_Portfolio-142B4A?style=for-the-badge&logo=googlechrome&logoColor=white)](https://www.akshaymurali.tech/)

---

<table>
  <tr>
    <td align="center"><h2>536K+</h2>Transactions Analysed</td>
    <td align="center"><h2>£10.63M</h2>Gross Merchandise Sales</td>
    <td align="center"><h2>65.58%</h2>Repeat Customer Rate</td>
    <td align="center"><h2>5</h2>Analytical Dashboard Pages</td>
  </tr>
</table>

</div>

---

## Table of Contents

- [Project Overview](#project-overview)
- [Live Interactive Dashboard](#live-interactive-dashboard)
- [Dashboard Preview](#dashboard-preview)
- [Business Objectives](#business-objectives)
- [Technical Architecture](#technical-architecture)
- [Technology Stack](#technology-stack)
- [Dataset Overview](#dataset-overview)
- [Project Workflow](#project-workflow)
- [Dashboard Features](#dashboard-features)
- [Key Business Findings](#key-business-findings)
- [Business Definitions and Limitations](#business-definitions-and-limitations)
- [Repository Structure](#repository-structure)
- [Installation and Execution](#installation-and-execution)
- [Cloud Deployment](#cloud-deployment)
- [Future Improvements](#future-improvements)
- [Acknowledgements](#acknowledgements)
- [Author](#author)

---

## Project Overview

This project analyses the **UCI Online Retail dataset**, containing 541,909 transaction records from a UK-based online retailer between December 2010 and December 2011.

The objective is to transform raw transactional data into a structured analytical dataset, investigate key business questions, and develop interactive dashboards that support data-driven business decisions.

The project demonstrates a complete analytics lifecycle, including:

- Data cleaning, preprocessing, and validation.
- SQL-based business analysis.
- Dimensional data modelling using a star schema.
- KPI development and DAX calculations.
- Interactive business intelligence reporting.
- Web-based dashboard development.
- Standalone cloud deployment.

Two complementary dashboard implementations were developed:

| Dashboard | Purpose |
| :--- | :--- |
| **Power BI** | Business intelligence reporting using dimensional modelling and DAX measures. |
| **Streamlit** | Publicly accessible interactive analytics application deployed on Streamlit Community Cloud. |

---

## Live Interactive Dashboard

The Streamlit dashboard provides public access to all five analytical pages without requiring Power BI Desktop or a PostgreSQL connection.

**[Launch E-Commerce Analytics Dashboard](https://akshay-ecommerce-analytics.streamlit.app/)**

| Feature | Description |
| :--- | :--- |
| Hosting | Streamlit Community Cloud |
| Data source | Compressed Parquet datasets |
| Visualisation | Plotly |
| Analytical pages | 5 |
| Database dependency | None at runtime |
| Authentication | Not required |

The application uses analytical datasets exported from PostgreSQL, preserving the original data model while enabling independent cloud deployment.

---

## Dashboard Preview

### Executive Overview

![Executive Overview](documentation/screenshots/executive_overview.png)

<details>
<summary><b>View all dashboard pages</b></summary>

### Product Performance

![Product Performance](documentation/screenshots/product_performance.png)

### Customer Analytics

![Customer Analytics](documentation/screenshots/customer_analytics.png)

### Geographic Analytics

![Geographic Analytics](documentation/screenshots/geographic_analytics.png)

### Product Profitability

![Product Profitability](documentation/screenshots/product_profitability.png)

</details>

---

## Business Objectives

| Analytical Area | Business Objective |
| :--- | :--- |
| **Sales Performance** | Evaluate revenue trends, monthly performance, and overall sales contribution. |
| **Product Performance** | Identify high-performing products and investigate cancellation activity. |
| **Customer Analytics** | Understand purchasing behaviour, customer contribution, and repeat purchasing patterns. |
| **Geographic Analysis** | Evaluate international sales performance, market concentration, and cancellation patterns. |
| **Profitability Analysis** | Estimate product-level gross profit and evaluate alternative cost scenarios. |

---

## Technical Architecture

```mermaid
flowchart TD
    A["UCI Online Retail Dataset<br/>541,909 Raw Transactions"]
    B["Python and Pandas<br/>Data Cleaning and Validation"]
    C["Cleaned Dataset<br/>536,641 Transactions"]
    D["PostgreSQL<br/>SQL Analysis and Analytical Views"]
    E["Dimensional Data Model<br/>Fact and Dimension Tables"]
    F["Power BI Desktop<br/>Power Query and DAX"]
    G["Parquet Export<br/>Six Analytical Datasets"]
    H["Streamlit and Plotly<br/>Interactive Web Dashboard"]
    I["Streamlit Community Cloud"]
    J["Power BI Dashboard<br/>Five Analytical Pages"]
    K["Public Live Dashboard"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    E --> G
    F --> J
    G --> H
    H --> I
    I --> K

    classDef source fill:#142B4A,color:#FFFFFF,stroke:#142B4A
    classDef processing fill:#237A8B,color:#FFFFFF,stroke:#237A8B
    classDef storage fill:#336791,color:#FFFFFF,stroke:#336791
    classDef powerbi fill:#F2C811,color:#252423,stroke:#D4AA00
    classDef streamlit fill:#FF4B4B,color:#FFFFFF,stroke:#FF4B4B

    class A source
    class B,C processing
    class D,E,G storage
    class F,J powerbi
    class H,I,K streamlit
```

The architecture separates data preparation, analytical processing, dimensional modelling, visualisation, and deployment.

PostgreSQL serves as the analytical database, while the exported Parquet datasets allow the Streamlit application to operate independently without an external database connection.

---

## Technology Stack

| Technology | Application |
| :--- | :--- |
| **Python** | Data preprocessing, validation, analytical calculations, and application development |
| **Pandas** | Data cleaning, manipulation, transformation, and aggregation |
| **NumPy** | Numerical operations and analytical calculations |
| **PostgreSQL** | Relational data storage, SQL analysis, and analytical views |
| **SQL** | Business queries, aggregations, joins, and dimensional modelling |
| **Power BI Desktop** | Interactive business intelligence dashboards |
| **Power Query** | Data transformation and preparation |
| **DAX** | Business measures, KPIs, and analytical calculations |
| **Streamlit** | Interactive web-based dashboard development |
| **Plotly** | Interactive charts and data visualisation |
| **Apache Parquet** | Compressed analytical data storage |
| **PyArrow** | Parquet data export and loading |
| **Git and GitHub** | Version control and project documentation |
| **Streamlit Community Cloud** | Public application hosting and deployment |

---

## Dataset Overview

**Source:** UCI Machine Learning Repository — Online Retail

[Access Original Dataset](https://archive.ics.uci.edu/dataset/352/online+retail)

| Dataset Attribute | Description |
| :--- | :--- |
| Original records | 541,909 |
| Cleaned records | 536,641 |
| Original fields | 8 |
| Start date | 1 December 2010 |
| End date | 9 December 2011 |
| Industry | E-Commerce / Online Retail |
| Currency | GBP (£) |
| Geographic coverage | 38 countries |

### Dataset Columns

| Column | Description |
| :--- | :--- |
| InvoiceNo | Transaction invoice identifier |
| StockCode | Product identifier |
| Description | Product description |
| Quantity | Number of units in the transaction |
| InvoiceDate | Transaction date and time |
| UnitPrice | Unit selling price |
| CustomerID | Customer identifier |
| Country | Country associated with the transaction |

The original raw dataset and intermediate processed CSV files are not included in this repository. Deployment-ready analytical Parquet datasets are included for the Streamlit application.

---

## Project Workflow

### 1. Data Cleaning and Preprocessing

Data cleaning and validation were performed using Python and Pandas.

Key operations included:

- Removing exact duplicate transaction records.
- Investigating missing customer identifiers and product descriptions.
- Standardising product descriptions.
- Classifying transaction records into meaningful transaction types.
- Creating line-level transaction values.
- Preserving cancellations, financial adjustments, and unusual transactions for separate analysis.
- Validating transaction classifications and cleaned data.

#### Data Cleaning Results

| Metric | Result |
| :--- | ---: |
| Original records | 541,909 |
| Exact duplicates removed | 5,268 |
| Final records | 536,641 |
| Missing Customer IDs | 135,037 |
| Missing descriptions | 1,454 |

#### Transaction Classification

| Transaction Type | Records |
| :--- | ---: |
| Merchandise Sale | 524,877 |
| Cancellation | 9,251 |
| Negative Quantity — Review | 1,336 |
| Zero-Priced Transaction | 1,174 |
| Financial Adjustment | 3 |
| **Total** | **536,641** |

The cleaned dataset was exported to CSV and loaded into PostgreSQL for structured business analysis.

### 2. SQL Analysis — PostgreSQL

PostgreSQL was used to perform structured business analysis and create reusable analytical views.

The SQL analysis covers:

- Data validation and reconciliation.
- Overall sales performance.
- Monthly sales trends.
- Month-over-month growth.
- Product performance and category mapping.
- Customer purchasing behaviour.
- Geographic sales analysis.
- Estimated product profitability.

Analytical views were developed to support dimensional modelling and dashboard integration.

### 3. Dimensional Data Modelling

A star-schema analytical model was developed using a central sales fact table and supporting dimension tables.

```mermaid
flowchart TD
    F["Fact Sales"]
    P["Dimension Product"]
    C["Dimension Customer"]
    D["Dimension Date"]
    G["Dimension Country"]
    A["Product Cost Assumptions"]

    P -->|One-to-Many| F
    C -->|One-to-Many| F
    D -->|One-to-Many| F
    G -->|One-to-Many| F
    A -.->|Estimated Product Costs| P

    classDef fact fill:#142B4A,color:#FFFFFF,stroke:#142B4A
    classDef dimension fill:#237A8B,color:#FFFFFF,stroke:#237A8B
    classDef cost fill:#E5A33D,color:#252423,stroke:#E5A33D

    class F fact
    class P,C,D,G dimension
    class A cost
```

| Analytical Object | Purpose |
| :--- | :--- |
| Fact Sales | Transaction-level sales and cancellation records |
| Dimension Product | Product attributes and category mapping |
| Dimension Customer | Customer identifiers |
| Dimension Date | Calendar and time-based analysis |
| Dimension Country | Geographic attributes |
| Product Cost Assumptions | Illustrative product-level cost estimates |

The model supports one-to-many relationships and single-direction filtering between the dimensions and central fact table.

### 4. DAX Measures and Business Metrics

Business measures were developed to support consistent KPI calculations across the Power BI dashboard.

| Category | Key Measures |
| :--- | :--- |
| Sales | Gross Merchandise Sales, Net Merchandise Sales, Cancellation Value |
| Transactions | Gross Units Sold, Sale Invoice IDs, Average Sale Invoice Value |
| Customers | Identifiable Purchasing Customers, Repeat Customers, One-Time Customers |
| Customer Behaviour | Repeat Customer Rate, Average Customer Spend |
| Geography | Country Sales Share, Cancellation Value Ratio |
| Profitability | Estimated COGS, Estimated Gross Profit, Estimated Gross Margin |
| Coverage | Gross Sales Covered |

Measures distinguish between overall merchandise transactions and identifiable-customer metrics to maintain analytical consistency.

### 5. Power BI Dashboard Development

A five-page Power BI dashboard was developed using:

- Interactive KPI cards.
- Line charts.
- Horizontal and vertical bar charts.
- Donut charts.
- Detailed analytical tables.
- Consistent business metric definitions.
- Dimensional data modelling.
- DAX-based calculations.

### 6. Streamlit Dashboard Development

The Power BI dashboard was recreated as a standalone web-based analytics application using Streamlit and Plotly.

The application preserves the five analytical pages, business calculations, chart layouts, KPI cards, and visual design.

### 7. Parquet Data Integration

Six analytical datasets were exported from PostgreSQL into compressed Parquet files.

| File | Records | Approximate Size |
| :--- | ---: | ---: |
| `fact.parquet` | 536,641 | 3.36 MB |
| `product.parquet` | 3,958 | 0.12 MB |
| `customer.parquet` | 4,373 | 0.03 MB |
| `date.parquet` | 396 | 0.01 MB |
| `country.parquet` | 38 | < 0.01 MB |
| `cost.parquet` | 20 | < 0.01 MB |
| **Total** | | **~3.52 MB** |

This approach eliminates the requirement for a live PostgreSQL connection during application execution and reduces deployment complexity.

---

## Dashboard Features

Both dashboard implementations cover five analytical areas.

<details open>
<summary><b>01 — Executive Overview</b></summary>

Provides a high-level view of overall business performance.

- Gross merchandise sales.
- Net merchandise sales.
- Identifiable sale invoice IDs.
- Identifiable purchasing customers.
- Monthly gross merchandise sales trend.
- Top countries by gross sales.
- Top-performing products.
- Key business insights.

</details>

<details>
<summary><b>02 — Product Performance</b></summary>

Examines product-level sales and cancellation activity.

- Physical product gross sales.
- Gross units sold.
- Cancellation value.
- Cancellation value ratio.
- Revenue contribution by product category.
- Top products by cancellation value.
- Detailed product performance table.

</details>

<details>
<summary><b>03 — Customer Analytics</b></summary>

Explores customer purchasing patterns and customer contribution.

- Identifiable purchasing customers.
- Repeat customers.
- Repeat customer rate.
- Average customer spend.
- Repeat versus one-time customer distribution.
- Top customers by gross sales.
- Detailed customer performance table.

</details>

<details>
<summary><b>04 — Geographic Analytics</b></summary>

Evaluates sales distribution and market concentration across countries.

- Countries served.
- UK gross sales share.
- Top five country sales share.
- UK sale invoice ID share.
- Average sale invoice value by country.
- Cancellation value ratio by country.
- Detailed country performance table.

</details>

<details>
<summary><b>05 — Product Profitability</b></summary>

Estimates product-level profitability using illustrative cost assumptions.

- Estimated gross profit.
- Estimated cost of goods sold.
- Estimated gross margin.
- Gross sales coverage.
- Top products by estimated gross profit.
- Optimistic, baseline, and conservative cost scenarios.
- Detailed product profitability table.

</details>

---

## Key Business Findings

### Sales Performance

| Business Metric | Result |
| :--- | ---: |
| Gross Merchandise Sales | £10,631,048.74 |
| Cancellation Value | £893,979.73 |
| Net Merchandise Sales | £9,737,069.01 |
| Highest Sales Month | November 2011 |
| UK Gross Sales Share | 84.57% |

- Gross merchandise sales exceeded £10.63 million.
- November 2011 recorded the highest monthly gross merchandise sales at approximately £1.50 million.
- The United Kingdom represented the dominant market.

### Product Performance

- The Regency Cakestand 3 Tier was among the highest-performing products by gross sales.
- Product category mapping distinguished physical products from fees, vouchers, adjustments, and other non-standard categories.
- Cancellation activity was analysed separately rather than treating all negative transactions as confirmed product returns.

### Customer Analytics

| Customer Metric | Result |
| :--- | ---: |
| Identifiable Purchasing Customers | 4,338 |
| Repeat Customers | 2,845 |
| One-Time Customers | 1,493 |
| Repeat Customer Rate | 65.58% |

- Approximately two-thirds of identifiable purchasing customers made repeat purchases.
- The top 10% of identifiable customers contributed approximately 59.89% of cancellation-adjusted customer transaction value.

### Geographic Performance

| Market Metric | Result |
| :--- | ---: |
| Countries Served | 38 |
| UK Gross Sales Share | 84.57% |
| Top Five Country Sales Share | 94.04% |

- Sales were highly concentrated in the United Kingdom.
- The Netherlands, EIRE, Germany, and France were among the largest international markets.

### Estimated Product Profitability

Profitability analysis was conducted for 20 selected products using illustrative product cost assumptions.

| Profitability Metric | Result |
| :--- | ---: |
| Covered Gross Sales | £1,208,029.94 |
| Estimated COGS | £724,126.63 |
| Estimated Gross Profit | £483,903.31 |
| Estimated Gross Margin | 40.06% |
| Gross Sales Covered | 11.36% |

#### Cost Scenario Analysis

| Scenario | Assumed Product Cost |
| :--- | ---: |
| Optimistic | 50% of historical average selling price |
| Baseline | 60% of historical average selling price |
| Conservative | 70% of historical average selling price |

These scenarios demonstrate how estimated profitability changes under alternative product cost assumptions.

---

## Business Definitions and Limitations

### Business Definitions

| Metric | Definition |
| :--- | :--- |
| Gross Merchandise Sales | Positive merchandise-sale transaction value before cancellation adjustments. |
| Cancellation Value | Absolute value of transactions classified as cancellations. |
| Net Merchandise Sales | Gross merchandise sales minus cancellation transaction value. |
| Sale Invoice IDs | Distinct invoice identifiers associated with merchandise-sale records. |
| Identifiable Customers | Customers with a non-missing CustomerID. |
| Estimated Gross Profit | Covered gross merchandise sales minus estimated product costs. |

### Profitability Limitations

The original dataset does not contain actual supplier costs, shipping expenses, operating costs, taxes, or marketing expenditure.

Consequently:

- Product costs are illustrative assumptions.
- The baseline cost assumption is 60% of historical average selling price.
- Profitability analysis covers 20 selected products.
- Selected products represent 11.36% of gross merchandise sales.
- Estimated gross profit should not be interpreted as actual accounting profit.
- Cancellation transactions are not treated as confirmed physical returns or inventory reversals.

### Dataset Limitations

- December 2011 contains data only through 9 December and is therefore incomplete.
- Missing CustomerIDs prevent customer-level attribution for a substantial portion of transactions.
- Negative quantity transactions are reviewed separately and are not automatically classified as refunds.
- Country-level customer metrics require careful interpretation because customer activity can span multiple countries.
- The deployed dashboard uses a static historical dataset rather than a live transaction feed.

---

## Repository Structure

```text
E-Commerce-Analytics/
│
├── documentation/
│   ├── data_dictionary.md
│   ├── data_cleaning_documentation.md
│   ├── geographic_analysis.md
│   ├── business_findings.md
│   └── screenshots/
│       ├── executive_overview.png
│       ├── product_performance.png
│       ├── customer_analytics.png
│       ├── geographic_analytics.png
│       └── product_profitability.png
│
├── powerbi/
│   └── e-commerce.pbix
│
├── python/
│   ├── data/
│   │   ├── fact.parquet
│   │   ├── product.parquet
│   │   ├── customer.parquet
│   │   ├── date.parquet
│   │   ├── country.parquet
│   │   └── cost.parquet
│   │
│   ├── 04_clean_data.py
│   ├── export_data.py
│   ├── app.py
│   └── requirements.txt
│
├── sql/
│   ├── 01_data_validation.sql
│   ├── 02_overall_sales_performance.sql
│   ├── 03_monthly_sales_trends.sql
│   ├── 04_month_over_month_growth.sql
│   ├── 05_product_analysis.sql
│   ├── 05a_product_category_mapping.sql
│   ├── 06_customer_analysis.sql
│   ├── 07_geographic_analysis.sql
│   ├── 08_profitability_analysis.sql
│   └── 09_powerbi_data_model.sql
│
├── .gitignore
└── Readme.md
```

Local database credentials, virtual environments, raw datasets, and intermediate processed CSV files are excluded from version control.

---

## Installation and Execution

### Option 1 — Access the Live Dashboard

No installation or configuration is required.

[Launch Live Streamlit Dashboard](https://akshay-ecommerce-analytics.streamlit.app/)

### Option 2 — Run Streamlit Locally

#### Prerequisites

- Python
- Git
- pip

#### Clone the Repository

```bash
git clone https://github.com/AkshayM2503/E-Commerce-Analytics.git
cd E-Commerce-Analytics
```

#### Create a Virtual Environment

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

#### Install Dependencies

```bash
pip install -r python/requirements.txt
```

#### Launch the Application

```bash
streamlit run python/app.py
```

The dashboard will be available at:

```text
http://localhost:8501
```

No PostgreSQL connection, API keys, or database credentials are required to run the standalone Streamlit application.

### Option 3 — Reproduce the Complete Analytics Pipeline

#### Prerequisites

- Python
- PostgreSQL
- pgAdmin or psql
- Power BI Desktop

#### Step 1 — Download the Original Dataset

Download the Online Retail dataset from the UCI Machine Learning Repository.

Place the Excel file in:

```text
data/raw/Online Retail.xlsx
```

#### Step 2 — Run Data Cleaning

```bash
python python/04_clean_data.py
```

The processed dataset is generated in:

```text
data/processed/online_retail_stage1.csv
```

#### Step 3 — Create the PostgreSQL Database

```sql
CREATE DATABASE ecommerce_analytics;
```

Load the processed CSV into the staging table and execute the SQL scripts in sequence, following the documented table and view dependencies.

#### Step 4 — Open the Power BI Dashboard

```text
powerbi/e-commerce.pbix
```

Configure the PostgreSQL connection if necessary and refresh the data.

#### Step 5 — Export Analytical Datasets

Configure the local PostgreSQL connection and install the dependencies required by the export script.

Run:

```bash
cd python
python export_data.py
```

This regenerates the six analytical Parquet datasets used by the standalone Streamlit application.

---

## Cloud Deployment

The Streamlit application is deployed on Streamlit Community Cloud directly from the GitHub repository.

| Deployment Setting | Configuration |
| :--- | :--- |
| Platform | Streamlit Community Cloud |
| Repository | AkshayM2503/E-Commerce-Analytics |
| Branch | main |
| Application entry point | `python/app.py` |
| Dependencies | `python/requirements.txt` |
| Data storage | Apache Parquet |
| External database | Not required |
| Database credentials | Not required |

### Deployment Workflow

```mermaid
flowchart LR
    A["PostgreSQL"] --> B["Parquet Export"]
    B --> C["GitHub Repository"]
    C --> D["Streamlit Cloud"]
    D --> E["Public Dashboard"]

    classDef database fill:#336791,color:#FFFFFF,stroke:#336791
    classDef processing fill:#237A8B,color:#FFFFFF,stroke:#237A8B
    classDef repository fill:#24292E,color:#FFFFFF,stroke:#24292E
    classDef deployment fill:#FF4B4B,color:#FFFFFF,stroke:#FF4B4B

    class A database
    class B processing
    class C repository
    class D,E deployment
```

The standalone deployment architecture provides:

- Independent application execution.
- Compressed analytical data storage.
- Reduced infrastructure requirements.
- No external database hosting costs.
- No database credentials in the deployed application.
- Public access through a web browser.

---

## Future Improvements

Potential extensions to the project include:

- Automated data ingestion and scheduled refresh pipelines.
- Incremental data loading and historical snapshot tracking.
- Customer segmentation using RFM analysis.
- Customer lifetime value estimation.
- Sales forecasting and predictive analytics.
- Improved product cost assumptions using actual supplier cost data.
- Return and refund reconciliation using detailed transaction records.
- Additional profitability analysis incorporating shipping and operating expenses.
- Automated data quality and dashboard validation tests.

---

## Acknowledgements

**Dataset:** UCI Machine Learning Repository — Online Retail

The original dataset is publicly available through the UCI Machine Learning Repository.

[Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail)

---

## Author

<div align="center">

### Akshay Murali

**MSc Computer Science | Data Analytics & Engineering**

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/AkshayM2503)
[![Portfolio](https://img.shields.io/badge/Portfolio-142B4A?style=for-the-badge&logo=googlechrome&logoColor=white)](https://www.akshaymurali.tech/)
[![Live Dashboard](https://img.shields.io/badge/Live_Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://akshay-ecommerce-analytics.streamlit.app/)

</div>

---

<div align="center">

<i>This project was developed for educational and portfolio purposes. Business metrics and profitability estimates are based on the source dataset and explicitly documented analytical assumptions.</i>

</div>