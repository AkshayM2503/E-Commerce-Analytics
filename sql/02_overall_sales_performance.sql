-- E-Commerce Analytics
-- Query 02: Overall Sales Performance
-- Purpose: Calculate high-level sales and transaction KPIs

SELECT
    COUNT(DISTINCT "InvoiceNo") AS distinct_invoices,

    COUNT(*) AS total_invoice_lines,

    SUM("Quantity") AS total_recorded_quantity,

    ROUND(
        SUM("LineAmount") FILTER (
            WHERE "TransactionType" = 'Merchandise Sale'
        ), 2
    ) AS gross_merchandise_sales,

    ROUND(
        -SUM("LineAmount") FILTER (
            WHERE "TransactionType" = 'Cancellation'
        ), 2
    ) AS cancellation_value,

    ROUND(
        SUM("LineAmount"), 2
    ) AS total_signed_transaction_value

FROM online_retail_staging;