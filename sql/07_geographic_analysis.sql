
-- ============================================================
-- PROJECT: E-COMMERCE ANALYTICS
-- FILE: 07_geographic_analysis.sql
-- PURPOSE: Geographic sales performance
-- SOURCE: online_retail_staging
-- ============================================================


-- ============================================================
-- QUERY 07A: OVERALL GEOGRAPHIC SALES PERFORMANCE
-- ============================================================
-- Business question:
-- Which countries generate the highest merchandise sales?
--
-- Includes transactions with missing CustomerID.
-- Only merchandise sales and cancellations are included.
--
-- Net merchandise sales:
-- Gross merchandise sales - Cancellation value.

WITH country_sales AS (
    SELECT
        "Country",

        SUM("Quantity") FILTER (
            WHERE "TransactionType" = 'Merchandise Sale'
        ) AS units_sold,

        COUNT(DISTINCT "InvoiceNo") FILTER (
            WHERE "TransactionType" = 'Merchandise Sale'
        ) AS sale_invoices,

        SUM("LineAmount") FILTER (
            WHERE "TransactionType" = 'Merchandise Sale'
        ) AS gross_sales,

        -SUM("LineAmount") FILTER (
            WHERE "TransactionType" = 'Cancellation'
        ) AS cancellation_value,

        SUM("LineAmount") FILTER (
            WHERE "TransactionType" IN (
                'Merchandise Sale',
                'Cancellation'
            )
        ) AS net_sales

    FROM online_retail_staging

    GROUP BY "Country"
)

SELECT
    "Country",

    units_sold,

    sale_invoices,

    ROUND(gross_sales, 2) AS gross_sales,

    ROUND(cancellation_value, 2) AS cancellation_value,

    ROUND(net_sales, 2) AS net_sales,

    ROUND(
        100.0 * net_sales /
        NULLIF(SUM(net_sales) OVER (), 0),
        2
    ) AS net_sales_contribution_pct

FROM country_sales

ORDER BY net_sales DESC;



-- ============================================================
-- QUERY 07B: AVERAGE ORDER VALUE BY COUNTRY
-- ============================================================
-- Business question:
-- Which countries have the highest average merchandise-sale
-- invoice value?
--
-- Minimum threshold: 20 distinct sale invoices.
-- AOV = Gross merchandise sales / distinct sale invoices.

SELECT
    "Country",

    COUNT(DISTINCT "InvoiceNo") AS total_sale_invoices,

    COUNT(*) AS merchandise_sale_lines,

    ROUND(
        SUM("LineAmount"), 2
    ) AS gross_merchandise_sales,

    ROUND(
        SUM("LineAmount") /
        NULLIF(COUNT(DISTINCT "InvoiceNo"), 0),
        2
    ) AS average_order_value

FROM online_retail_staging

WHERE "TransactionType" = 'Merchandise Sale'

GROUP BY "Country"

HAVING COUNT(DISTINCT "InvoiceNo") >= 20

ORDER BY average_order_value DESC;


-- ============================================================
-- QUERY 07C: COUNTRY ORDER VOLUME AND REVENUE CONTRIBUTION
-- ============================================================

WITH country_metrics AS (
    SELECT
        "Country",

        COUNT(DISTINCT "InvoiceNo") AS sale_invoices,

        SUM("LineAmount") AS gross_sales

    FROM online_retail_staging

    WHERE "TransactionType" = 'Merchandise Sale'

    GROUP BY "Country"
)

SELECT
    "Country",

    sale_invoices,

    ROUND(gross_sales, 2) AS gross_sales,

    ROUND(
        100.0 * sale_invoices /
        NULLIF(SUM(sale_invoices) OVER (), 0),
        2
    ) AS order_contribution_pct,

    ROUND(
        100.0 * gross_sales /
        NULLIF(SUM(gross_sales) OVER (), 0),
        2
    ) AS revenue_contribution_pct

FROM country_metrics

ORDER BY sale_invoices DESC;


-- ============================================================
-- QUERY 07D: CANCELLATION ANALYSIS BY COUNTRY
-- ============================================================
-- Business question:
-- Which countries have the highest cancellation value
-- relative to gross merchandise sales?
--
-- Cancellation value is displayed as a positive amount.
-- Cancellation rate = Cancellation value / Gross sales.
--
-- IMPORTANT:
-- This is a transaction-based cancellation indicator.
-- It is NOT a confirmed customer refund or return rate.

WITH country_cancellations AS (
    SELECT
        "Country",

        SUM("LineAmount") FILTER (
            WHERE "TransactionType" = 'Merchandise Sale'
        ) AS gross_sales,

        -SUM("LineAmount") FILTER (
            WHERE "TransactionType" = 'Cancellation'
        ) AS cancellation_value,

        COUNT(DISTINCT "InvoiceNo") FILTER (
            WHERE "TransactionType" = 'Merchandise Sale'
        ) AS sale_invoices,

        COUNT(DISTINCT "InvoiceNo") FILTER (
            WHERE "TransactionType" = 'Cancellation'
        ) AS cancellation_invoices,

        COUNT(*) FILTER (
            WHERE "TransactionType" = 'Cancellation'
        ) AS cancellation_lines

    FROM online_retail_staging

    GROUP BY "Country"
)

SELECT
    "Country",

    sale_invoices,
    cancellation_invoices,
    cancellation_lines,

    ROUND(gross_sales, 2) AS gross_sales,

    ROUND(
        COALESCE(cancellation_value, 0), 2
    ) AS cancellation_value,

    ROUND(
        100.0 * COALESCE(cancellation_value, 0) /
        NULLIF(gross_sales, 0),
        2
    ) AS cancellation_value_pct

FROM country_cancellations

WHERE gross_sales > 0

ORDER BY cancellation_value_pct DESC;


-- ============================================================
-- QUERY 07E: GEOGRAPHIC REVENUE CONCENTRATION
-- ============================================================
-- Business question:
-- How concentrated is the retailer's gross merchandise
-- revenue across its countries?

WITH country_sales AS (
    SELECT
        "Country",
        SUM("LineAmount") AS gross_sales
    FROM online_retail_staging
    WHERE "TransactionType" = 'Merchandise Sale'
    GROUP BY "Country"
),

ranked_countries AS (
    SELECT
        "Country",
        gross_sales,
        RANK() OVER (ORDER BY gross_sales DESC) AS country_rank,
        SUM(gross_sales) OVER (
            ORDER BY gross_sales DESC
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS cumulative_sales,
        SUM(gross_sales) OVER () AS total_sales
    FROM country_sales
)

SELECT
    "Country",
    country_rank,
    ROUND(gross_sales, 2) AS gross_sales,

    ROUND(
        100.0 * gross_sales / NULLIF(total_sales, 0),
        2
    ) AS revenue_contribution_pct,

    ROUND(
        100.0 * cumulative_sales / NULLIF(total_sales, 0),
        2
    ) AS cumulative_revenue_contribution_pct

FROM ranked_countries
ORDER BY country_rank;
