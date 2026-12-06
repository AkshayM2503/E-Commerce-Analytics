-- E-Commerce Analytics
-- Query 03: Monthly Sales Trends
-- Purpose: Analyse monthly revenue, orders, units and AOV

WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', "InvoiceDate") AS sales_month,

        SUM("LineAmount") AS gross_revenue,

        COUNT(DISTINCT "InvoiceNo") AS total_orders,

        SUM("Quantity") AS units_sold

    FROM online_retail_staging

    WHERE "TransactionType" = 'Merchandise Sale'

    GROUP BY DATE_TRUNC('month', "InvoiceDate")
)

SELECT
    TO_CHAR(sales_month, 'YYYY-MM') AS month,

    ROUND(gross_revenue, 2) AS gross_revenue,

    total_orders,

    units_sold,

    ROUND(
        gross_revenue / NULLIF(total_orders, 0), 2
    ) AS average_order_value

FROM monthly_sales

ORDER BY sales_month;