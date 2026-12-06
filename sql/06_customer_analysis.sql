
-- ============================================================
-- PROJECT: E-COMMERCE ANALYTICS
-- FILE: 06_customer_analysis.sql
-- DATABASE: ecommerce_analytics
-- SOURCE TABLE: online_retail_staging
--
-- PURPOSE:
-- Customer overview, repeat purchasing, customer value,
-- revenue concentration, purchase frequency and geography.
--
-- CUSTOMER POPULATION:
-- Identifiable customers (CustomerID IS NOT NULL).
-- ============================================================


-- ============================================================
-- QUERY 06A: CUSTOMER OVERVIEW
-- ============================================================
-- Business question:
-- How many identifiable customers have merchandise sales?
--
-- Metrics:
-- Unique customers
-- Merchandise-sale invoice lines
-- Distinct merchandise-sale invoices
-- Gross customer sales
-- Average gross invoice value

SELECT
    COUNT(DISTINCT "CustomerID") AS unique_customers,

    COUNT(*) AS identifiable_customer_lines,

    COUNT(DISTINCT "InvoiceNo") AS customer_invoice_count,

    ROUND(SUM("LineAmount"), 2) AS customer_gross_sales,

    ROUND(
        SUM("LineAmount") /
        NULLIF(COUNT(DISTINCT "InvoiceNo"), 0),
        2
    ) AS average_invoice_value

FROM online_retail_staging

WHERE "CustomerID" IS NOT NULL
  AND "TransactionType" = 'Merchandise Sale';


-- ============================================================
-- QUERY 06B: REPEAT CUSTOMER ANALYSIS
-- ============================================================
-- Business question:
-- How many identifiable customers purchased more than once?
--
-- Repeat customer:
-- Customer with more than one distinct merchandise-sale invoice.

WITH customer_orders AS (
    SELECT
        "CustomerID",

        COUNT(DISTINCT "InvoiceNo") AS total_orders,

        ROUND(SUM("LineAmount"), 2) AS gross_customer_sales

    FROM online_retail_staging

    WHERE "CustomerID" IS NOT NULL
      AND "TransactionType" = 'Merchandise Sale'

    GROUP BY "CustomerID"
)

SELECT
    COUNT(*) AS total_customers,

    COUNT(*) FILTER (
        WHERE total_orders > 1
    ) AS repeat_customers,

    COUNT(*) FILTER (
        WHERE total_orders = 1
    ) AS one_time_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE total_orders > 1
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS repeat_customer_rate,

    ROUND(
        AVG(total_orders), 2
    ) AS average_orders_per_customer

FROM customer_orders;


-- ============================================================
-- QUERY 06C: TOP 20 CUSTOMERS BY GROSS SALES
-- ============================================================
-- Business question:
-- Which customers contribute the highest gross merchandise sales?
--
-- Note:
-- This ranking does not subtract cancellation values.

SELECT
    "CustomerID",

    COUNT(DISTINCT "InvoiceNo") AS total_orders,

    SUM("Quantity") AS total_units_purchased,

    ROUND(
        SUM("LineAmount"), 2
    ) AS gross_customer_sales,

    ROUND(
        SUM("LineAmount") /
        NULLIF(COUNT(DISTINCT "InvoiceNo"), 0),
        2
    ) AS average_invoice_value

FROM online_retail_staging

WHERE "CustomerID" IS NOT NULL
  AND "TransactionType" = 'Merchandise Sale'

GROUP BY "CustomerID"

ORDER BY gross_customer_sales DESC

LIMIT 20;


-- ============================================================
-- QUERY 06D: INVESTIGATE UNUSUAL HIGH-VALUE CUSTOMERS
-- ============================================================
-- Business question:
-- Are unusually large customer sales offset by cancellations?
--
-- Customers investigated:
-- 12346 and 16446.

SELECT
    "CustomerID",
    "InvoiceNo",
    "InvoiceDate",
    "StockCode",
    "StandardDescription",
    "Quantity",
    "UnitPrice",
    "LineAmount",
    "TransactionType"

FROM online_retail_staging

WHERE "CustomerID" IN (16446, 12346)

ORDER BY
    "CustomerID",
    "InvoiceDate",
    "InvoiceNo";


-- ============================================================
-- QUERY 06E: TOP 20 CUSTOMERS BY NET MERCHANDISE SALES
-- ============================================================
-- Business question:
-- Which customers generate the highest sales after recorded
-- cancellation transactions are deducted?
--
-- Net merchandise sales:
-- Merchandise Sale value + Cancellation value.
--
-- Cancellation values are already negative in the source.

SELECT
    "CustomerID",

    COUNT(DISTINCT "InvoiceNo") FILTER (
        WHERE "TransactionType" = 'Merchandise Sale'
    ) AS gross_sale_invoices,

    ROUND(
        SUM("LineAmount") FILTER (
            WHERE "TransactionType" = 'Merchandise Sale'
        ), 2
    ) AS gross_sales,

    ROUND(
        -SUM("LineAmount") FILTER (
            WHERE "TransactionType" = 'Cancellation'
        ), 2
    ) AS cancellation_value,

    ROUND(
        SUM("LineAmount") FILTER (
            WHERE "TransactionType" IN (
                'Merchandise Sale',
                'Cancellation'
            )
        ), 2
    ) AS net_merchandise_sales

FROM online_retail_staging

WHERE "CustomerID" IS NOT NULL

GROUP BY "CustomerID"

HAVING
    SUM("LineAmount") FILTER (
        WHERE "TransactionType" = 'Merchandise Sale'
    ) > 0

ORDER BY net_merchandise_sales DESC

LIMIT 20;


-- ============================================================
-- QUERY 06F: CUSTOMER REVENUE CONCENTRATION
-- ============================================================
-- Business question:
-- How much revenue is generated by the highest-spending
-- customer segments?
--
-- Population:
-- Customers with at least one merchandise-sale record.
--
-- NTILE(10):
-- Divides customers into ten approximately equal-sized groups.
-- Decile 1 contains the highest-spending customers.

WITH customer_sales AS (
    SELECT
        "CustomerID",

        SUM("LineAmount") FILTER (
            WHERE "TransactionType" IN (
                'Merchandise Sale',
                'Cancellation'
            )
        ) AS net_sales

    FROM online_retail_staging

    WHERE "CustomerID" IS NOT NULL

    GROUP BY "CustomerID"

    HAVING COUNT(*) FILTER (
        WHERE "TransactionType" = 'Merchandise Sale'
    ) > 0
),

ranked_customers AS (
    SELECT
        "CustomerID",
        net_sales,

        NTILE(10) OVER (
            ORDER BY net_sales DESC
        ) AS customer_decile

    FROM customer_sales
)

SELECT
    customer_decile,

    COUNT(*) AS customer_count,

    ROUND(
        SUM(net_sales), 2
    ) AS net_sales,

    ROUND(
        100.0 * SUM(net_sales)
        / NULLIF(
            (SELECT SUM(net_sales) FROM customer_sales),
            0
        ),
        2
    ) AS revenue_contribution_pct

FROM ranked_customers

GROUP BY customer_decile

ORDER BY customer_decile;


-- ============================================================
-- QUERY 06G: DAYS BETWEEN CUSTOMER PURCHASES
-- ============================================================
-- Business question:
-- How long does it take customers to make another purchase?
--
-- Uses distinct merchandise-sale invoices and their first
-- recorded invoice timestamp.

WITH customer_invoices AS (
    SELECT
        "CustomerID",
        "InvoiceNo",
        MIN("InvoiceDate") AS invoice_date

    FROM online_retail_staging

    WHERE "CustomerID" IS NOT NULL
      AND "TransactionType" = 'Merchandise Sale'

    GROUP BY
        "CustomerID",
        "InvoiceNo"
),

purchase_intervals AS (
    SELECT
        "CustomerID",
        invoice_date,

        LAG(invoice_date) OVER (
            PARTITION BY "CustomerID"
            ORDER BY invoice_date
        ) AS previous_purchase_date

    FROM customer_invoices
),

customer_gaps AS (
    SELECT
        "CustomerID",

        EXTRACT(
            EPOCH FROM (
                invoice_date - previous_purchase_date
            )
        ) / 86400.0 AS days_between_purchases

    FROM purchase_intervals

    WHERE previous_purchase_date IS NOT NULL
)

SELECT
    COUNT(*) AS repeat_purchase_intervals,

    COUNT(DISTINCT "CustomerID")
        AS customers_with_repeat_purchases,

    ROUND(
        AVG(days_between_purchases)::numeric, 2
    ) AS average_days_between_purchases,

    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (
            ORDER BY days_between_purchases
        )::numeric, 2
    ) AS median_days_between_purchases

FROM customer_gaps;


-- ============================================================
-- QUERY 06H: CUSTOMER PERFORMANCE BY COUNTRY
-- ============================================================
-- Business question:
-- Which countries generate the most identifiable-customer
-- merchandise sales?
--
-- Note:
-- Country belongs to each transaction, not permanently
-- to the customer.
--
-- This query includes all identifiable CustomerIDs with
-- records in each country, including cancellation-only IDs.

SELECT
    "Country",

    COUNT(DISTINCT "CustomerID") AS unique_customers,

    COUNT(DISTINCT "InvoiceNo") FILTER (
        WHERE "TransactionType" = 'Merchandise Sale'
    ) AS sale_invoices,

    ROUND(
        SUM("LineAmount") FILTER (
            WHERE "TransactionType" IN (
                'Merchandise Sale',
                'Cancellation'
            )
        ), 2
    ) AS net_merchandise_sales,

    ROUND(
        SUM("LineAmount") FILTER (
            WHERE "TransactionType" IN (
                'Merchandise Sale',
                'Cancellation'
            )
        ) /
        NULLIF(
            COUNT(DISTINCT "CustomerID"), 0
        ), 2
    ) AS net_sales_per_customer

FROM online_retail_staging

WHERE "CustomerID" IS NOT NULL

GROUP BY "Country"

ORDER BY net_merchandise_sales DESC

LIMIT 15;


-- ============================================================
-- END OF CUSTOMER ANALYSIS
-- ============================================================
