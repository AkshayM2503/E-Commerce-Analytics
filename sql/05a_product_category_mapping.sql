
-- ============================================================
-- FILE: 05a_product_category_mapping.sql
-- PROJECT: E-Commerce Analytics
-- PURPOSE: Classify StockCodes into analytical categories
-- SOURCE: online_retail_staging
-- ============================================================


-- 1. CREATE PRODUCT CATEGORY VIEW
-- ------------------------------------------------------------
-- Categories:
-- Physical Product
-- Fees, Charges and Adjustments
-- Samples
-- Inventory Adjustment / Review
-- Inventory Disposal / Damage
-- Gift Vouchers
-- Other / Investigate

CREATE OR REPLACE VIEW vw_product_category AS

SELECT DISTINCT
    "StockCode",
    "StandardDescription",

    CASE
        WHEN UPPER("StockCode") IN (
            'DOT',
            'POST',
            'C2',
            'M',
            'AMAZONFEE',
            'BANK CHARGES',
            'CRUK',
            'D',
            'B'
        )
            THEN 'Fees, Charges and Adjustments'

        WHEN UPPER("StockCode") = 'S'
            THEN 'Samples'

        WHEN UPPER("StockCode") IN (
            '79323GR',
            '79323LP'
        )
            THEN 'Inventory Adjustment / Review'

        WHEN LOWER("StockCode") LIKE 'gift_0001_%'
            THEN 'Gift Vouchers'

        WHEN "StandardDescription" ~* (
            'thrown away|throw away|unsaleable|destroyed|damage|ebay|rusty'
        )
            THEN 'Inventory Disposal / Damage'

        WHEN "StandardDescription" =
            'Unknown product description'
            THEN 'Other / Investigate'

        ELSE 'Physical Product'
    END AS product_category

FROM online_retail_staging;


-- 2. VALIDATE PRODUCT CATEGORY MAPPING
-- ------------------------------------------------------------

SELECT
    product_category,
    COUNT(DISTINCT "StockCode") AS stock_codes
FROM vw_product_category
GROUP BY product_category
ORDER BY stock_codes DESC;
