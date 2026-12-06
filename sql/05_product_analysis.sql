
-- ============================================================
-- FILE: 05_product_analysis.sql
-- PROJECT: E-Commerce Analytics
-- PURPOSE: Product performance and cancellation analysis
-- SOURCE: online_retail_staging
-- CATEGORY VIEW: vw_product_category
-- ============================================================


-- ============================================================
-- QUERY 05.1: OVERALL PRODUCT CATEGORY PERFORMANCE
-- ============================================================
-- Business question:
-- How do different product and transaction categories compare?
--
-- Note:
-- Values are based on the original transaction classifications.
-- This query includes cancellations separately.

SELECT
    p.product_category,
    s."TransactionType",

    COUNT(*) AS transaction_lines,

    COUNT(DISTINCT s."StockCode") AS stock_codes,

    SUM(s."Quantity") AS total_quantity,

    ROUND(SUM(s."LineAmount"), 2) AS transaction_value

FROM online_retail_staging s

JOIN vw_product_category p
    ON s."StockCode" = p."StockCode"
    AND s."StandardDescription" = p."StandardDescription"

GROUP BY
    p.product_category,
    s."TransactionType"

ORDER BY
    p.product_category,
    s."TransactionType";


-- ============================================================
-- QUERY 05.2: TOP 20 PHYSICAL PRODUCTS BY NET SALES
-- ============================================================
-- Business question:
-- Which physical products generate the highest net transaction value?
--
-- Gross Sales = positive merchandise sales
-- Cancellation Value = negative cancellation value shown as positive
-- Net Sales = Gross Sales - Cancellation Value

SELECT
    s."StockCode",
    s."StandardDescription",

    SUM(s."Quantity") FILTER (
        WHERE s."TransactionType" = 'Merchandise Sale'
    ) AS gross_units_sold,

    COUNT(DISTINCT s."InvoiceNo") FILTER (
        WHERE s."TransactionType" = 'Merchandise Sale'
    ) AS gross_orders,

    ROUND(
        SUM(s."LineAmount") FILTER (
            WHERE s."TransactionType" = 'Merchandise Sale'
        ), 2
    ) AS gross_sales,

    ROUND(
        -SUM(s."LineAmount") FILTER (
            WHERE s."TransactionType" = 'Cancellation'
        ), 2
    ) AS cancellation_value,

    ROUND(
        SUM(s."LineAmount") FILTER (
            WHERE s."TransactionType" IN (
                'Merchandise Sale',
                'Cancellation'
            )
        ), 2
    ) AS net_sales

FROM online_retail_staging s

JOIN vw_product_category p
    ON s."StockCode" = p."StockCode"
    AND s."StandardDescription" = p."StandardDescription"

WHERE p.product_category = 'Physical Product'

GROUP BY
    s."StockCode",
    s."StandardDescription"

HAVING
    SUM(s."LineAmount") FILTER (
        WHERE s."TransactionType" = 'Merchandise Sale'
    ) > 0

ORDER BY net_sales DESC
LIMIT 20;


-- ============================================================
-- QUERY 05.3: PRODUCT CANCELLATION ANALYSIS
-- ============================================================
-- Business question:
-- Which products have the highest cancellation value relative
-- to their gross merchandise sales?
--
-- This is a cancellation-value ratio, NOT a customer return rate.

SELECT
    s."StockCode",
    s."StandardDescription",

    COUNT(*) FILTER (
        WHERE s."TransactionType" = 'Merchandise Sale'
    ) AS sale_lines,

    COUNT(*) FILTER (
        WHERE s."TransactionType" = 'Cancellation'
    ) AS cancellation_lines,

    ROUND(
        SUM(s."LineAmount") FILTER (
            WHERE s."TransactionType" = 'Merchandise Sale'
        ), 2
    ) AS gross_sales,

    ROUND(
        -SUM(s."LineAmount") FILTER (
            WHERE s."TransactionType" = 'Cancellation'
        ), 2
    ) AS cancellation_value,

    ROUND(
        100.0 *
        -SUM(s."LineAmount") FILTER (
            WHERE s."TransactionType" = 'Cancellation'
        )
        /
        NULLIF(
            SUM(s."LineAmount") FILTER (
                WHERE s."TransactionType" = 'Merchandise Sale'
            ), 0
        ), 2
    ) AS cancellation_value_pct

FROM online_retail_staging s

JOIN vw_product_category p
    ON s."StockCode" = p."StockCode"
    AND s."StandardDescription" = p."StandardDescription"

WHERE p.product_category = 'Physical Product'

GROUP BY
    s."StockCode",
    s."StandardDescription"

HAVING
    SUM(s."LineAmount") FILTER (
        WHERE s."TransactionType" = 'Merchandise Sale'
    ) > 0

    AND COUNT(*) FILTER (
        WHERE s."TransactionType" = 'Cancellation'
    ) > 0

ORDER BY cancellation_value_pct DESC
LIMIT 20;


-- ============================================================
-- QUERY 05.4: INVESTIGATE INVENTORY DISPOSAL RECORDS
-- ============================================================
-- Business question:
-- Which records indicate damaged, destroyed or disposed inventory?
--
-- These are retained in the source dataset but excluded from
-- normal physical-product performance analysis.

SELECT
    "StockCode",
    "StandardDescription",

    COUNT(*) AS record_count,

    COUNT(*) FILTER (
        WHERE "TransactionType" = 'Merchandise Sale'
    ) AS sale_records,

    COUNT(*) FILTER (
        WHERE "TransactionType" = 'Cancellation'
    ) AS cancellation_records,

    COUNT(*) FILTER (
        WHERE "TransactionType" = 'Negative Quantity - Review'
    ) AS review_records,

    ROUND(SUM("LineAmount"), 2) AS total_value

FROM online_retail_staging

WHERE "StandardDescription" ~* (
    'thrown away|throw away|unsaleable|destroyed|damage|ebay|rusty'
)

GROUP BY
    "StockCode",
    "StandardDescription"

ORDER BY record_count DESC;


-- ============================================================
-- QUERY 05.5: DETAILED HIGH-VALUE CANCELLATIONS
-- ============================================================
-- Business question:
-- What individual transactions explain unusually high
-- cancellation values for selected products?

SELECT
    "InvoiceNo",
    "StockCode",
    "StandardDescription",
    "InvoiceDate",
    "Quantity",
    "UnitPrice",
    "LineAmount"

FROM online_retail_staging

WHERE "TransactionType" = 'Cancellation'

AND "StockCode" IN (
    '23166',
    '23113',
    '85232B',
    '23056',
    '23843',
    '35400'
)

ORDER BY
    "StockCode",
    ABS("LineAmount") DESC;


-- ============================================================
-- QUERY 05.6: MATCH ORIGINAL SALE AND CANCELLATION
-- ============================================================
-- Business question:
-- Can we identify an exact sale and cancellation pair?
--
-- Verified example:
-- StockCode 23843
-- Invoice 581483: +80,995 units
-- Invoice C581484: -80,995 units
-- Both at GBP 2.08 per unit.

SELECT
    "InvoiceNo",
    "StockCode",
    "StandardDescription",
    "InvoiceDate",
    "Quantity",
    "UnitPrice",
    "LineAmount",
    "TransactionType"

FROM online_retail_staging

WHERE
    (
        "StockCode" = '23166'
        AND "InvoiceNo" = '541433'
    )

    OR

    (
        "StockCode" = '23843'
        AND "InvoiceNo" IN (
            '581483',
            'C581484'
        )
    )

ORDER BY
    "StockCode",
    "InvoiceDate";
