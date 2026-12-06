SELECT COUNT(*) AS total_records
FROM online_retail_staging;
SELECT *
FROM online_retail_staging
LIMIT 10;
SELECT
    "TransactionType",
    COUNT(*) AS record_count,
    ROUND(SUM("LineAmount"), 2) AS total_value
FROM online_retail_staging
GROUP BY "TransactionType"
ORDER BY record_count DESC;
SELECT
    COUNT(*) AS total_records,
    COUNT("CustomerID") AS identified_customer_rows,
    COUNT(*) - COUNT("CustomerID") AS missing_customer_rows,
    COUNT(DISTINCT "CustomerID") AS unique_customers
FROM online_retail_staging;