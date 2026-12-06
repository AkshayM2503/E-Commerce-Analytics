-- ============================================================
-- QUERY 09A: PRODUCT DIMENSION
-- ============================================================

CREATE OR REPLACE VIEW vw_dim_product AS

SELECT
    UPPER(BTRIM("StockCode")) AS product_key,

    MIN("StockCode") AS stock_code,

    MAX("StandardDescription") AS product_name,

    MAX(product_category) AS product_category

FROM vw_product_category

GROUP BY UPPER(BTRIM("StockCode"));

SELECT
    COUNT(*) AS product_count,
    COUNT(DISTINCT product_key) AS unique_product_keys,
    COUNT(*) FILTER (
        WHERE product_name = 'Unknown product description'
    ) AS unknown_products
FROM vw_dim_product;

-- ============================================================
-- QUERY 09B: CUSTOMER DIMENSION
-- ============================================================

CREATE OR REPLACE VIEW vw_dim_customer AS

SELECT DISTINCT
    "CustomerID" AS customer_key,
    'Identified Customer' AS customer_status

FROM online_retail_staging

WHERE "CustomerID" IS NOT NULL

UNION ALL

SELECT
    0 AS customer_key,
    'Unknown / Not Identified' AS customer_status;

SELECT
    COUNT(*) AS customer_records,
    COUNT(DISTINCT customer_key) AS unique_customer_keys,
    COUNT(*) FILTER (
        WHERE customer_status = 'Unknown / Not Identified'
    ) AS unknown_customer_records
FROM vw_dim_customer;

-- ============================================================
-- QUERY 09C: DATE DIMENSION
-- ============================================================

CREATE OR REPLACE VIEW vw_dim_date AS

SELECT
    date_value::DATE AS date_key,

    EXTRACT(YEAR FROM date_value)::INTEGER AS year,

    EXTRACT(QUARTER FROM date_value)::INTEGER AS quarter,

    EXTRACT(MONTH FROM date_value)::INTEGER AS month_number,

    TO_CHAR(date_value, 'Month') AS month_name,

    TO_CHAR(date_value, 'Mon YYYY') AS month_year,

    TO_CHAR(date_value, 'YYYY-MM') AS year_month_sort,

    EXTRACT(ISODOW FROM date_value)::INTEGER AS weekday_number,

    TO_CHAR(date_value, 'Day') AS weekday_name

FROM GENERATE_SERIES(
    DATE '2010-12-01',
    DATE '2011-12-31',
    INTERVAL '1 day'
) AS date_value;

SELECT
    COUNT(*) AS total_dates,
    MIN(date_key) AS first_date,
    MAX(date_key) AS last_date,
    COUNT(DISTINCT date_key) AS unique_dates
FROM vw_dim_date;

-- ============================================================
-- QUERY 09D: COUNTRY DIMENSION
-- ============================================================

CREATE OR REPLACE VIEW vw_dim_country AS

SELECT
    ROW_NUMBER() OVER (ORDER BY "Country")::INTEGER
        AS country_key,

    "Country" AS country_name

FROM (
    SELECT DISTINCT "Country"
    FROM online_retail_staging
) countries;

SELECT
    COUNT(*) AS country_records,
    COUNT(DISTINCT country_key) AS unique_country_keys,
    COUNT(*) FILTER (
        WHERE country_name IS NULL
    ) AS missing_country_names
FROM vw_dim_country;

-- ============================================================
-- QUERY 09E: FACT SALES VIEW
-- ============================================================

CREATE OR REPLACE VIEW vw_fact_sales AS

SELECT
    s."InvoiceNo" AS invoice_number,

    UPPER(BTRIM(s."StockCode")) AS product_key,

    COALESCE(s."CustomerID", 0) AS customer_key,

    d.date_key,

    c.country_key,

    s."Quantity" AS quantity,

    s."UnitPrice" AS unit_price,

    s."LineAmount" AS line_amount,

    s."TransactionType" AS transaction_type,

    s."InvoiceDate" AS invoice_timestamp,

    s."CustomerIDStatus" AS customer_id_status

FROM online_retail_staging s

LEFT JOIN vw_dim_date d
    ON s."InvoiceDate"::DATE = d.date_key

LEFT JOIN vw_dim_country c
    ON s."Country" = c.country_name;

SELECT
    COUNT(*) AS fact_rows,

    COUNT(*) FILTER (
        WHERE date_key IS NULL
    ) AS missing_date_keys,

    COUNT(*) FILTER (
        WHERE country_key IS NULL
    ) AS missing_country_keys,

    COUNT(*) FILTER (
        WHERE product_key IS NULL
    ) AS missing_product_keys,

    COUNT(*) FILTER (
        WHERE customer_key = 0
    ) AS unknown_customer_rows

FROM vw_fact_sales;

-- ============================================================
-- QUERY 09F: STAR SCHEMA VALIDATION
-- ============================================================

SELECT 'Fact Sales' AS table_name, COUNT(*) AS row_count
FROM vw_fact_sales

UNION ALL

SELECT 'Product Dimension', COUNT(*)
FROM vw_dim_product

UNION ALL

SELECT 'Customer Dimension', COUNT(*)
FROM vw_dim_customer

UNION ALL

SELECT 'Date Dimension', COUNT(*)
FROM vw_dim_date

UNION ALL

SELECT 'Country Dimension', COUNT(*)
FROM vw_dim_country;