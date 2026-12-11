# E-Commerce Sales & Profitability Analytics

[![Live Dashboard](https://img.shields.io/badge/Streamlit-Live%20Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://akshay-ecommerce-analytics.streamlit.app/)

An end-to-end data analytics project exploring sales performance, product trends, customer purchasing behaviour, geographic markets, and estimated product profitability using Python, PostgreSQL, Power BI, and Streamlit.

## Live Interactive Dashboard

**[Launch the E-Commerce Analytics Dashboard](https://akshay-ecommerce-analytics.streamlit.app/)**

The Streamlit application recreates the five analytical pages of the Power BI dashboard and is deployed on Streamlit Community Cloud. It uses six compressed Parquet datasets exported from PostgreSQL, totalling approximately 3.52 MB. The hosted application requires no external database connection or database credentials.

## Project Overview

This project analyses the **UCI Online Retail dataset**, containing over 500,000 transaction records from a UK-based online retailer between December 2010 and December 2011.

The objective is to transform raw transactional data into a structured analytical dataset, investigate key business questions, and develop interactive Power BI and Streamlit dashboards that supports data-driven business decisions.

The project follows an end-to-end analytics workflow, from data cleaning and validation to SQL analysis, data modelling, DAX calculations, and dashboard development.

## Business Objectives

The analysis focuses on five key areas:

1. **Sales Performance:** Understand revenue trends, monthly performance, and overall sales contribution.
2. **Product Performance:** Identify top-performing products, analyse sales volumes, and investigate cancellation activity.
3. **Customer Analytics:** Examine repeat purchasing behaviour, customer contribution, and customer value.
4. **Geographic Analysis:** Evaluate country-level sales performance, market concentration, and cancellation patterns.
5. **Profitability Analysis:** Estimate product-level gross profit and assess profitability under different cost assumptions.

## Technology Stack

| **Technology**   | **Purpose**                                      |
| ---------------- | ------------------------------------------------ |
| Python           | Data cleaning, preprocessing, and validation     |
| Pandas & NumPy   | Data manipulation and analysis                   |
| PostgreSQL       | Data storage, SQL analysis, and analytical views |
| Power BI Desktop | Interactive dashboard development                |
| Power Query      | Data transformation and preparation              |
| DAX              | Measures, KPIs, and analytical calculations      |
| Streamlit        | Interactive web dashboard and cloud deployment |
| Plotly           | Interactive charts and visualisations |
| Apache Parquet & PyArrow | Compressed analytical datasets and data loading |
| Git & GitHub     | Version control and project documentation        |

## Dataset

**Source:** UCI Machine Learning Repository – Online Retail

The dataset contains transactions from a UK-based online retailer.

- Original records: 541,909
- Original date range: 1 December 2010 – 9 December 2011
- Original fields: 8
- Transaction-level data with product, invoice, customer, date, quantity, price, and country information.

### Dataset Columns

| **Column**  | **Description**                         |
| ----------- | --------------------------------------- |
| InvoiceNo   | Transaction invoice identifier          |
| StockCode   | Product identifier                      |
| Description | Product description                     |
| Quantity    | Number of units in the transaction      |
| InvoiceDate | Transaction date and time               |
| UnitPrice   | Unit selling price                      |
| CustomerID  | Customer identifier                     |
| Country     | Country associated with the transaction |

**Note:** The original dataset is not included in this repository. Refer to the UCI repository to obtain the source data. The derived Parquet snapshots required by the Streamlit dashboard are included.

## Project Workflow

### 1. Data Cleaning & Preprocessing

Performed using Python and Pandas.

Key operations:

- Removed exact duplicate records.
- Investigated missing product descriptions and customer identifiers.
- Standardised product descriptions for analysis.
- Classified transaction records into meaningful transaction types.
- Created a line-level transaction value column.
- Preserved cancellation, adjustment, and unusual transaction records for separate analysis.
- Validated cleaned data and transaction classifications.

**Cleaning results:**

| **Metric**                      | **Result** |
| ------------------------------- | ---------- |
| Original records                | 541,909    |
| Exact duplicate records removed | 5,268      |
| Final records                   | 536,641    |
| Missing Customer IDs            | 135,037    |
| Missing descriptions            | 1,454      |

Transaction classification:

| **Transaction Type**       | **Records** |
| -------------------------- | ----------- |
| Merchandise Sale           | 524,877     |
| Cancellation               | 9,251       |
| Negative Quantity - Review | 1,336       |
| Zero-Priced Transaction    | 1,174       |
| Financial Adjustment       | 3           |

The cleaned dataset was exported to CSV and loaded into PostgreSQL for further analysis.

### 2. SQL Analysis – PostgreSQL

PostgreSQL was used to perform structured business analysis and create reusable analytical views.

Key analyses:

- Overall sales performance
- Monthly sales trends
- Month-over-month growth
- Product performance and category mapping
- Customer purchasing behaviour
- Geographic sales analysis
- Estimated product profitability

Additional analytical views were created to support Power BI dimensional modelling.

### 3. Data Modelling – Power BI

Developed a dimensional model using a central fact table and supporting dimension tables.

**Model structure:**

- Fact Sales
- Dimension Product
- Dimension Customer
- Dimension Date
- Dimension Country
- Product Cost Assumptions

The model uses one-to-many relationships from the dimension tables to the central fact table, with single-direction filtering.

Power Query was used to prepare keys, standardise data types, and ensure consistent relationships.

### 4. DAX Measures & Business Metrics

Developed DAX measures for:

- Gross Merchandise Sales
- Cancellation Value
- Net Merchandise Sales
- Gross Units Sold
- Merchandise Sale Invoice IDs
- Average Sales Invoice Value
- Identifiable Purchasing Customers
- Repeat Customers
- One-Time Customers
- Repeat Customer Rate
- Average Customer Spend
- Country Sales Share
- Cancellation Value Ratio
- Estimated COGS
- Estimated Gross Profit
- Estimated Gross Margin
- Gross Sales Covered

Measures distinguish between all merchandise transactions and identifiable-customer metrics to avoid mixing customer-level and overall sales calculations.

### 5. Streamlit Development & Deployment

The Power BI dashboard was recreated in Streamlit using Python and Plotly. PostgreSQL analytical views and product cost assumptions were exported as Parquet snapshots using `python/export_data.py`. The standalone application loads these snapshots from `python/data/`, preserving the existing analytical calculations without requiring a live database.

```mermaid
flowchart LR
    A[UCI Online Retail] --> B[Python cleaning]
    B --> C[PostgreSQL analytical views]
    C --> D[Power BI dashboard]
    C --> E[Parquet snapshots]
    E --> F[Streamlit application]
    F --> G[Streamlit Community Cloud]
```

## Power BI & Streamlit Dashboards

The interactive dashboard contains five analytical pages.

### 1. Executive Overview

Provides a high-level view of business performance.

- Gross merchandise sales
- Net merchandise sales
- Identifiable sale invoice IDs
- Identifiable purchasing customers
- Monthly gross sales trend
- Sales contribution by country
- Top-performing products
- Key business insights

### 2. Product Performance

Examines product-level sales and cancellation activity.

- Physical product gross sales
- Gross units sold
- Cancellation value
- Cancellation value ratio
- Revenue contribution by product category
- Top products by cancellation value
- Product performance details

### 3. Customer Analytics

Explores customer purchasing patterns and customer contribution.

- Identifiable purchasing customers
- Repeat customers
- Repeat customer rate
- Average customer spend
- Repeat versus one-time customer distribution
- Top customers by gross sales
- Customer performance details

### 4. Geographic Analytics

Evaluates sales distribution and market concentration across countries.

- Countries served
- UK gross sales share
- Top five country sales share
- UK sale invoice ID share
- Average sale invoice value by country
- Cancellation value ratio by country
- Country performance details

### 5. Product Profitability

Estimates product-level profitability using illustrative cost assumptions.

- Estimated gross profit
- Estimated cost of goods sold
- Estimated gross margin
- Gross sales coverage
- Top products by estimated gross profit
- Optimistic, baseline, and conservative cost scenarios
- Product profitability details

## Key Business Findings

### Sales Performance

- Gross merchandise sales reached approximately **£10.63 million**.
- Cancellation transaction value was approximately **£893,979.73**.
- Net merchandise sales after cancellation transaction value were approximately **£9.74 million**.
- November 2011 recorded the highest monthly gross merchandise sales at approximately **£1.50 million**.
- The United Kingdom contributed approximately **84.57%** of gross merchandise sales.

### Product Performance

- The Regency Cakestand 3 Tier was among the highest-performing products by sales value.
- Product category mapping identified physical products alongside fees, vouchers, adjustments, and other non-standard categories.
- Cancellation activity was analysed separately rather than automatically treating all negative transactions as confirmed product returns.

### Customer Analytics

- 4,338 identifiable purchasing customers were recorded.
- 2,845 customers were classified as repeat customers.
- The repeat customer rate was approximately **65.58%**.
- The top 10% of identifiable customers contributed approximately **59.89%** of cancellation-adjusted customer transaction value.

### Geographic Performance

- The United Kingdom accounted for approximately **84.57%** of gross merchandise sales.
- The top five countries contributed approximately **94.04%** of gross merchandise sales.
- The Netherlands, EIRE, Germany, and France were among the largest markets outside the UK.

### Estimated Profitability

For the 20 selected products covered by the cost assumptions:

| **Metric**             | **Result**    |
| ---------------------- | ------------- |
| Covered Gross Sales    | £1,208,029.94 |
| Estimated COGS         | £724,126.63   |
| Estimated Gross Profit | £483,903.31   |
| Estimated Gross Margin | 40.06%        |
| Gross Sales Covered    | 11.36%        |

Three cost scenarios were evaluated:

- Optimistic: 50% of historical average selling price
- Baseline: 60% of historical average selling price
- Conservative: 70% of historical average selling price

These scenarios help assess how estimated profitability changes when assumed product costs vary.

## Important Business Definitions & Limitations

To maintain analytical accuracy, the following distinctions are applied throughout the project.

**Gross Merchandise Sales:** Positive merchandise-sale transaction value before cancellation adjustments.

**Cancellation Value:** The absolute value of transactions classified as cancellations. This is not necessarily a confirmed refund or physical product return.

**Net Merchandise Sales:** Gross merchandise sales minus cancellation transaction value.

**Sale Invoice IDs:** Distinct invoice identifiers associated with merchandise-sale records. They should not automatically be interpreted as completed customer orders.

**Identifiable Customers:** Customer records with a non-missing CustomerID. Customer-level metrics exclude transactions without an identifiable customer.

**Estimated Gross Profit:** Covered gross merchandise sales minus estimated product costs for selected products.

### Profitability Limitations

The original dataset does not contain actual supplier costs, shipping expenses, operating costs, taxes, or marketing expenditure.

Consequently:

- Product costs are illustrative assumptions.
- The baseline cost assumption is 60% of historical average selling price.
- The profitability analysis covers 20 selected products, representing 11.36% of gross merchandise sales.
- Estimated gross profit is not actual accounting profit.
- Cancellation transactions are not treated as confirmed physical returns or inventory reversals.

### Dataset Limitations

- December 2011 contains data only through 9 December and is therefore incomplete.
- Missing CustomerIDs prevent customer-level attribution for a substantial portion of transactions.
- Negative quantity transactions are reviewed separately and are not automatically classified as refunds.
- Country-level customer metrics should be interpreted carefully because customer activity can span multiple countries.

## Repository Structure

```
E-Commerce-Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── python/
│   ├── 04_clean_data.py
│   ├── app.py
│   ├── export_data.py
│   ├── requirements.txt
│   └── data/
│       ├── fact.parquet
│       ├── product.parquet
│       ├── customer.parquet
│       ├── date.parquet
│       ├── country.parquet
│       └── cost.parquet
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
├── documentation/
│   ├── data_dictionary.md
│   ├── data_cleaning_documentation.md
│   ├── geographic_analysis.md
│   └── business_findings.md
│
├── powerbi/
│   ├── e-commerce.pbix
│   └── screenshots/
│
├── .gitignore
└── Readme.md

```

*The structure above represents the intended repository organisation. File names and folders should be adjusted to match the final committed project.*

## How to Run the Streamlit Dashboard

The live dashboard is available at [Streamlit Community Cloud](https://akshay-ecommerce-analytics.streamlit.app/). To run it locally:

```bash
git clone https://github.com/AkshayM2503/E-Commerce-Analytics.git
cd E-Commerce-Analytics
python -m pip install -r python/requirements.txt
streamlit run python/app.py
```

The six Parquet snapshots are included in the repository. No PostgreSQL server, raw Excel dataset or secrets file is required to run the Streamlit dashboard.

### Cloud Deployment

- Repository: `AkshayM2503/E-Commerce-Analytics`
- Branch: `main`
- Main file: `python/app.py`
- Dependencies: `python/requirements.txt`
- Data: `python/data/`
- Secrets: not required

To regenerate the snapshots from a local PostgreSQL database, configure local database credentials in `python/.streamlit/secrets.toml` and run `python export_data.py` from the `python` directory. The local credentials directory is excluded from Git.

## How to Reproduce the Original Analytics Pipeline

### Prerequisites

- Python 3.x
- PostgreSQL
- pgAdmin or psql
- Power BI Desktop

### 1. Clone the Repository

```
git clone https://github.com/AkshayM2503/E-Commerce-Analytics.git
cd E-Commerce-Analytics
```

### 2. Install Python Dependencies

```
pip install -r python/requirements.txt
```

### 3. Obtain the Dataset

Download the Online Retail dataset from the UCI Machine Learning Repository and place the Excel file in:

```
data/raw/Online Retail.xlsx

```

### 4. Run Data Cleaning

```
python python/04_clean_data.py
```

The processed dataset will be generated in:

```
data/processed/online_retail_stage1.csv

```

### 5. Load Data into PostgreSQL

Create a PostgreSQL database named:

```
CREATE DATABASE ecommerce_analytics;
```

Load the processed CSV into the staging table and execute the SQL scripts in sequence, using the documented table and view dependencies.

### 6. Open the Power BI Dashboard

Open:

```
powerbi/e-commerce.pbix

```

Configure the PostgreSQL connection if necessary and refresh the data.

## Future Improvements

Potential extensions to the project include:

- Automated data ingestion and scheduled refresh pipelines.
- Incremental data loading and historical snapshot tracking.
- Improved product cost assumptions using actual supplier cost data.
- Return and refund reconciliation using more detailed transaction records.
- Customer segmentation using RFM analysis.
- Additional profitability analysis incorporating shipping and operating expenses.
- Automated regeneration of Parquet snapshots when new source data becomes available.

## Acknowledgements

**Dataset:** UCI Machine Learning Repository – Online Retail

Dataset reference:\
[https://archive.ics.uci.edu/dataset/352/online+retail](https://archive.ics.uci.edu/dataset/352/online+retail)

## Author

**Akshay Murali**

MSc Computer Science | Data Analytics & Engineering

GitHub: [https://github.com/AkshayM2503](https://github.com/AkshayM2503)

Portfolio: [https://www.akshaymurali.tech](https://www.akshaymurali.tech/)

---

*This project was developed for educational and portfolio purposes. Business metrics and profitability estimates are based on the source dataset and explicitly documented analytical assumptions.*