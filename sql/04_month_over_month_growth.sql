-- E-Commerce Analytics
-- Query 04: Month-over-Month Revenue Growth
-- Purpose: Calculate monthly revenue changes and growth rates

WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', "InvoiceDate") AS sales_month,
        SUM("LineAmount") AS gross_revenue

    FROM online_retail_staging

    WHERE "TransactionType" = 'Merchandise Sale'

    GROUP BY DATE_TRUNC('month', "InvoiceDate")
),

revenue_comparison AS (
    SELECT
        sales_month,
        gross_revenue,

        LAG(gross_revenue) OVER (
            ORDER BY sales_month
        ) AS previous_month_revenue

    FROM monthly_sales
)

SELECT
    TO_CHAR(sales_month, 'YYYY-MM') AS month,

    ROUND(gross_revenue, 2) AS current_revenue,

    ROUND(previous_month_revenue, 2) AS previous_revenue,

    ROUND(
        gross_revenue - previous_month_revenue, 2
    ) AS revenue_change,

    ROUND(
        (
            (gross_revenue - previous_month_revenue)
            / NULLIF(previous_month_revenue, 0)
        ) * 100,
        2
    ) AS growth_percentage

FROM revenue_comparison

ORDER BY sales_month;