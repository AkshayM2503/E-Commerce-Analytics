
-- ============================================================
-- PROJECT: E-COMMERCE ANALYTICS
-- FILE: 08_profitability_analysis.sql
-- PURPOSE: Estimated product profitability analysis
-- ============================================================

-- ============================================================
-- QUERY 08A: CREATE PRODUCT COST ASSUMPTIONS TABLE
-- ============================================================
-- Business purpose:
-- Store illustrative unit costs separately from source
-- transaction data.
--
-- IMPORTANT:
-- These are assumed costs, NOT actual supplier costs.

CREATE TABLE IF NOT EXISTS product_cost_assumptions (
    "StockCode" VARCHAR(30) PRIMARY KEY,

    "StandardDescription" TEXT NOT NULL,

    assumed_unit_cost NUMERIC(12, 4) NOT NULL
        CHECK (assumed_unit_cost >= 0),

    assumption_basis VARCHAR(100) NOT NULL
        DEFAULT 'Illustrative estimate',

    cost_model_version VARCHAR(30) NOT NULL
        DEFAULT 'Version 1',

    created_at TIMESTAMP NOT NULL
        DEFAULT CURRENT_TIMESTAMP
);


-- ============================================================
-- QUERY 08A.1: TOP 20 PHYSICAL PRODUCTS FOR COST MODELLING
-- ============================================================

SELECT
    s."StockCode",
    s."StandardDescription",

    SUM(s."Quantity") FILTER (
        WHERE s."TransactionType" = 'Merchandise Sale'
    ) AS units_sold,

    ROUND(
        SUM(s."LineAmount") FILTER (
            WHERE s."TransactionType" = 'Merchandise Sale'
        ) /
        NULLIF(
            SUM(s."Quantity") FILTER (
                WHERE s."TransactionType" = 'Merchandise Sale'
            ), 0
        ),
        2
    ) AS average_selling_price

FROM online_retail_staging s

JOIN vw_product_category c
    ON s."StockCode" = c."StockCode"

WHERE s."TransactionType" = 'Merchandise Sale'
  AND c.product_category = 'Physical Product'

GROUP BY
    s."StockCode",
    s."StandardDescription"

HAVING SUM(s."Quantity") FILTER (
    WHERE s."TransactionType" = 'Merchandise Sale'
) > 0

ORDER BY
    SUM(s."LineAmount") FILTER (
        WHERE s."TransactionType" = 'Merchandise Sale'
    ) DESC

LIMIT 20;


-- ============================================================
-- QUERY 08A.2: TOP 20 PHYSICAL PRODUCTS BY NET SALES
-- ============================================================

WITH product_metrics AS (
    SELECT
        s."StockCode",
        s."StandardDescription",

        SUM(s."Quantity") FILTER (
            WHERE s."TransactionType" = 'Merchandise Sale'
        ) AS units_sold,

        SUM(s."LineAmount") FILTER (
            WHERE s."TransactionType" = 'Merchandise Sale'
        ) AS gross_sales,

        -SUM(s."LineAmount") FILTER (
            WHERE s."TransactionType" = 'Cancellation'
        ) AS cancellation_value,

        SUM(s."LineAmount") FILTER (
            WHERE s."TransactionType" IN (
                'Merchandise Sale',
                'Cancellation'
            )
        ) AS net_sales

    FROM online_retail_staging s

    JOIN vw_product_category c
        ON s."StockCode" = c."StockCode"

    WHERE c.product_category = 'Physical Product'

    GROUP BY
        s."StockCode",
        s."StandardDescription"
)

SELECT
    "StockCode",
    "StandardDescription",
    units_sold,

    ROUND(gross_sales, 2) AS gross_sales,
    ROUND(COALESCE(cancellation_value, 0), 2)
        AS cancellation_value,
    ROUND(net_sales, 2) AS net_sales,

    ROUND(
        gross_sales / NULLIF(units_sold, 0),
        2
    ) AS average_selling_price,

    ROUND(
        (gross_sales / NULLIF(units_sold, 0)) * 0.60,
        4
    ) AS illustrative_unit_cost

FROM product_metrics

WHERE units_sold > 0

ORDER BY net_sales DESC

LIMIT 20;


-- ============================================================
-- QUERY 08A.3: INSERT ILLUSTRATIVE PRODUCT COST ASSUMPTIONS
-- ============================================================
-- Assumption:
-- Unit cost = average selling price * 60%
--
-- These values are illustrative, not actual supplier costs.

INSERT INTO product_cost_assumptions (
    "StockCode",
    "StandardDescription",
    assumed_unit_cost,
    assumption_basis,
    cost_model_version
)
VALUES
('22423', 'REGENCY CAKESTAND 3 TIER', 7.5441,
 '60% of historical average selling price', 'Version 1'),

('47566', 'PARTY BUNTING', 3.2635,
 '60% of historical average selling price', 'Version 1'),

('85123A', 'WHITE HANGING HEART T-LIGHT HOLDER', 1.6651,
 '60% of historical average selling price', 'Version 1'),

('85099B', 'JUMBO BAG RED RETROSPOT', 1.1680,
 '60% of historical average selling price', 'Version 1'),

('23084', 'RABBIT NIGHT LIGHT', 1.3052,
 '60% of historical average selling price', 'Version 1'),

('22086', 'PAPER CHAIN KIT 50''S CHRISTMAS', 2.0138,
 '60% of historical average selling price', 'Version 1'),

('84879', 'ASSORTED COLOUR BIRD ORNAMENT', 0.9723,
 '60% of historical average selling price', 'Version 1'),

('79321', 'CHILLI LIGHTS', 3.1506,
 '60% of historical average selling price', 'Version 1'),

('22502', 'PICNIC BASKET WICKER SMALL', 15.9242,
 '60% of historical average selling price', 'Version 1'),

('22197', 'POPCORN HOLDER', 0.5413,
 '60% of historical average selling price', 'Version 1'),

('23298', 'SPOTTY BUNTING', 3.0580,
 '60% of historical average selling price', 'Version 1'),

('22386', 'JUMBO BAG PINK POLKADOT', 1.1862,
 '60% of historical average selling price', 'Version 1'),

('23203', 'JUMBO BAG VINTAGE DOILY', 1.2311,
 '60% of historical average selling price', 'Version 1'),

('21137', 'BLACK RECORD COVER FRAME', 2.0925,
 '60% of historical average selling price', 'Version 1'),

('22720', 'SET OF 3 CAKE TINS PANTRY DESIGN', 3.0556,
 '60% of historical average selling price', 'Version 1'),

('23284', 'DOORMAT KEEP CALM AND COME IN', 4.1699,
 '60% of historical average selling price', 'Version 1'),

('22960', 'JAM MAKING SET WITH JARS', 2.5589,
 '60% of historical average selling price', 'Version 1'),

('82484', 'WOOD BLACK BOARD ANT WHITE FINISH', 3.5895,
 '60% of historical average selling price', 'Version 1'),

('20725', 'LUNCH BAG RED RETROSPOT', 1.1073,
 '60% of historical average selling price', 'Version 1'),

('22114', 'HOT WATER BOTTLE TEA AND SYMPATHY', 3.4467,
 '60% of historical average selling price', 'Version 1')

ON CONFLICT ("StockCode")
DO UPDATE SET
    "StandardDescription" = EXCLUDED."StandardDescription",
    assumed_unit_cost = EXCLUDED.assumed_unit_cost,
    assumption_basis = EXCLUDED.assumption_basis,
    cost_model_version = EXCLUDED.cost_model_version;


SELECT
    COUNT(*) AS products_with_cost_assumptions,
    ROUND(SUM(assumed_unit_cost), 4) AS sum_of_assumed_unit_costs,
    MIN(assumed_unit_cost) AS lowest_unit_cost,
    MAX(assumed_unit_cost) AS highest_unit_cost
FROM product_cost_assumptions;

SELECT *
FROM product_cost_assumptions
ORDER BY "StockCode";


-- ============================================================
-- QUERY 08B: ESTIMATED COGS BY PRODUCT
-- ============================================================
-- Business question:
-- What is the estimated cost of goods sold for each product?
--
-- Only positive merchandise-sale quantities are included.
-- Products without cost assumptions are excluded from the
-- COGS calculation and identified separately.

WITH product_sales AS (
    SELECT
        "StockCode",
        "StandardDescription",

        SUM("Quantity") AS units_sold,

        SUM("LineAmount") AS gross_sales

    FROM online_retail_staging

    WHERE "TransactionType" = 'Merchandise Sale'

    GROUP BY
        "StockCode",
        "StandardDescription"
)

SELECT
    s."StockCode",
    s."StandardDescription",

    s.units_sold,

    ROUND(s.gross_sales, 2) AS gross_sales,

    c.assumed_unit_cost,

    ROUND(
        s.units_sold * c.assumed_unit_cost,
        2
    ) AS estimated_cogs,

    CASE
        WHEN c."StockCode" IS NOT NULL
            THEN 'Cost Available'
        ELSE 'Cost Assumption Missing'
    END AS cost_status

FROM product_sales s

LEFT JOIN product_cost_assumptions c
    ON s."StockCode" = c."StockCode"

ORDER BY estimated_cogs DESC NULLS LAST;

-- ============================================================
-- QUERY 08C: COST ASSUMPTION COVERAGE
-- ============================================================

SELECT
    COUNT(DISTINCT s."StockCode") AS total_products,

    COUNT(DISTINCT c."StockCode") AS products_with_cost,

    COUNT(DISTINCT s."StockCode")
        - COUNT(DISTINCT c."StockCode") AS products_without_cost,

    ROUND(
        100.0 * COUNT(DISTINCT c."StockCode")
        / NULLIF(COUNT(DISTINCT s."StockCode"), 0),
        2
    ) AS product_cost_coverage_pct,

    ROUND(SUM(s."LineAmount"), 2) AS total_gross_sales,

    ROUND(
        SUM(s."LineAmount") FILTER (
            WHERE c."StockCode" IS NOT NULL
        ),
        2
    ) AS sales_with_cost_assumptions,

    ROUND(
        100.0 * SUM(s."LineAmount") FILTER (
            WHERE c."StockCode" IS NOT NULL
        )
        / NULLIF(SUM(s."LineAmount"), 0),
        2
    ) AS revenue_cost_coverage_pct

FROM online_retail_staging s

LEFT JOIN product_cost_assumptions c
    ON s."StockCode" = c."StockCode"

WHERE s."TransactionType" = 'Merchandise Sale';

-- ============================================================
-- QUERY 08D: ESTIMATED GROSS PROFIT BY PRODUCT
-- ============================================================

WITH product_profitability AS (
    SELECT
        s."StockCode",
        s."StandardDescription",

        SUM(s."Quantity") AS units_sold,

        SUM(s."LineAmount") AS gross_sales,

        c.assumed_unit_cost,

        SUM(s."Quantity") * c.assumed_unit_cost
            AS estimated_cogs

    FROM online_retail_staging s

    INNER JOIN product_cost_assumptions c
        ON s."StockCode" = c."StockCode"

    WHERE s."TransactionType" = 'Merchandise Sale'

    GROUP BY
        s."StockCode",
        s."StandardDescription",
        c.assumed_unit_cost
)

SELECT
    "StockCode",
    "StandardDescription",
    units_sold,

    ROUND(gross_sales, 2) AS gross_sales,

    ROUND(estimated_cogs, 2) AS estimated_cogs,

    ROUND(gross_sales - estimated_cogs, 2)
        AS estimated_gross_profit,

    ROUND(
        100.0 * (gross_sales - estimated_cogs)
        / NULLIF(gross_sales, 0),
        2
    ) AS estimated_gross_margin_pct

FROM product_profitability

ORDER BY estimated_gross_profit DESC;

-- ============================================================
-- QUERY 08E: ESTIMATED PROFITABILITY SUMMARY
-- ============================================================

WITH product_profitability AS (
    SELECT
        s."StockCode",
        SUM(s."Quantity") AS units_sold,
        SUM(s."LineAmount") AS gross_sales,
        c.assumed_unit_cost,
        SUM(s."Quantity") * c.assumed_unit_cost AS estimated_cogs

    FROM online_retail_staging s

    INNER JOIN product_cost_assumptions c
        ON s."StockCode" = c."StockCode"

    WHERE s."TransactionType" = 'Merchandise Sale'

    GROUP BY
        s."StockCode",
        c.assumed_unit_cost
)

SELECT
    COUNT(*) AS products_analysed,

    SUM(units_sold) AS units_sold,

    ROUND(SUM(gross_sales), 2) AS gross_sales,

    ROUND(SUM(estimated_cogs), 2) AS estimated_cogs,

    ROUND(
        SUM(gross_sales) - SUM(estimated_cogs),
        2
    ) AS estimated_gross_profit,

    ROUND(
        100.0 * (SUM(gross_sales) - SUM(estimated_cogs))
        / NULLIF(SUM(gross_sales), 0),
        2
    ) AS estimated_gross_margin_pct

FROM product_profitability;

-- ============================================================
-- QUERY 08F: PROFITABILITY SENSITIVITY ANALYSIS
-- ============================================================

WITH product_sales AS (
    SELECT
        s."StockCode",
        SUM(s."Quantity") AS units_sold,
        SUM(s."LineAmount") AS gross_sales,
        c.assumed_unit_cost
    FROM online_retail_staging s
    INNER JOIN product_cost_assumptions c
        ON s."StockCode" = c."StockCode"
    WHERE s."TransactionType" = 'Merchandise Sale'
    GROUP BY
        s."StockCode",
        c.assumed_unit_cost
),

scenario_results AS (
    SELECT
        'Optimistic (50% cost)' AS scenario,
        SUM(units_sold) AS units_sold,
        SUM(gross_sales) AS gross_sales,
        SUM(units_sold * (assumed_unit_cost / 0.60) * 0.50)
            AS estimated_cogs
    FROM product_sales

    UNION ALL

    SELECT
        'Baseline (60% cost)',
        SUM(units_sold),
        SUM(gross_sales),
        SUM(units_sold * (assumed_unit_cost / 0.60) * 0.60)
    FROM product_sales

    UNION ALL

    SELECT
        'Conservative (70% cost)',
        SUM(units_sold),
        SUM(gross_sales),
        SUM(units_sold * (assumed_unit_cost / 0.60) * 0.70)
    FROM product_sales
)

SELECT
    scenario,
    units_sold,
    ROUND(gross_sales, 2) AS gross_sales,
    ROUND(estimated_cogs, 2) AS estimated_cogs,
    ROUND(gross_sales - estimated_cogs, 2)
        AS estimated_gross_profit,
    ROUND(
        100.0 * (gross_sales - estimated_cogs)
        / NULLIF(gross_sales, 0),
        2
    ) AS estimated_gross_margin_pct
FROM scenario_results
ORDER BY
    CASE scenario
        WHEN 'Optimistic (50% cost)' THEN 1
        WHEN 'Baseline (60% cost)' THEN 2
        WHEN 'Conservative (70% cost)' THEN 3
    END;