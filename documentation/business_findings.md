# E-Commerce Sales & Profitability Analytics
## Business Findings and Key Insights

### 1. Project Overview

This project analyses the UCI Online Retail dataset, containing 541,909 original transaction records from December 2010 to December 2011.

The analysis focuses on sales performance, product contribution, customer purchasing behaviour, geographic performance and scenario-based product profitability.

The dataset was cleaned by removing exact duplicates, standardising transaction classifications and retaining records with missing customer IDs for sales analysis.

### 2. Overall Sales Performance

| Metric | Result |
|---|---:|
| Original transaction rows | 541,909 |
| Rows after duplicate removal | 536,641 |
| Gross merchandise sales | £10,631,048.74 |
| Cancellation transaction value | £893,979.73 |
| Net merchandise sales after cancellations | £9,737,069.01 |
| Identifiable customers with merchandise sales | 4,338 |

**Key findings:**

- Gross merchandise sales were approximately £10.63 million.
- Recorded cancellations totalled approximately £893,980.
- November 2011 was the highest-revenue month, with £1.50 million in gross merchandise sales.
- October 2011 was the second-highest month, with £1.15 million.
- December 2011 contains data only through 9 December and is not comparable with complete months.

### 3. Product Performance

The highest-performing physical product by net merchandise sales was **Regency Cakestand 3 Tier**, with £164,459.49 after recorded cancellations.

Other strong contributors included:

- Party Bunting: £98,243.88
- White Hanging Heart T-Light Holder: £97,838.45
- Jumbo Bag Red Retrospot: £92,175.79
- Rabbit Night Light: £66,661.63

**Key finding:** A small group of products contributes substantial sales revenue. These products deserve attention when reviewing stock availability and product performance.

Some products also showed unusual cancellation patterns. For example, Paper Craft Little Birdie had a high-value sale that was fully cancelled shortly afterwards. This illustrates why gross sales alone can give a misleading view of product performance.

### 4. Customer Analysis

| Metric | Result |
|---|---:|
| Identifiable customers with merchandise sales | 4,338 |
| Repeat customers | 2,845 |
| One-time customers | 1,493 |
| Repeat customer rate | 65.58% |
| Average invoices per customer | 4.27 |
| Median time between purchases | 21.92 days |
| Average time between purchases | 39.97 days |

**Key findings:**

- Approximately 65.58% of identifiable purchasing customers had more than one merchandise-sale invoice.
- Customer revenue was highly concentrated.
- The top 10% of customers contributed 59.89% of cancellation-adjusted customer transaction value.
- The top 20% contributed 73.66%.
- Customer 14646 had the highest gross merchandise sales at £280,206.02.

**Business implication:** Retaining high-value customers is important. The business should also investigate opportunities to increase purchasing frequency among one-time and lower-value customers.

### 5. Geographic Performance

| Country | Gross merchandise sales | Revenue contribution |
|---|---:|---:|
| United Kingdom | £8,990,682.03 | 84.57% |
| Netherlands | £285,446.34 | 2.69% |
| EIRE | £283,140.52 | 2.66% |
| Germany | £228,678.40 | 2.15% |
| France | £209,625.37 | 1.97% |
| Australia | £138,453.81 | 1.30% |

**Key findings:**

- The United Kingdom generated 84.57% of gross merchandise sales.
- The Netherlands had a relatively high average order value of £3,036.66, based on 94 sale invoices.
- EIRE and Australia also generated relatively high revenue compared with their order volumes.
- The business is heavily dependent on the UK market.

**Business implication:** Protect the UK customer base while investigating expansion opportunities in selected international markets. Evaluate shipping and operating costs before making expansion decisions.

### 6. Estimated Product Profitability

The dataset does not contain actual supplier costs. Therefore, a separate product cost assumptions table was created.

The baseline assumption was:

**Illustrative unit cost = 60% of historical average selling price.**

| Metric | Result |
|---|---:|
| Products with sales | 3,921 |
| Products with cost assumptions | 20 |
| Product cost coverage | 0.51% |
| Revenue coverage | 11.34% |
| Gross sales covered | £1,206,077.46 |
| Estimated COGS | £723,640.42 |
| Estimated gross profit | £482,437.04 |
| Estimated gross margin | 40.00% |

The analysis also tested three cost scenarios:

| Scenario | Assumed cost percentage | Estimated gross profit |
|---|---:|---:|
| Optimistic | 50% | £603,043.78 |
| Baseline | 60% | £482,437.04 |
| Conservative | 70% | £361,830.30 |

**Key finding:** Estimated gross profit is sensitive to the assumed product cost percentage. The results are scenario estimates for 20 selected products, not actual company-wide profitability.

### 7. Business Recommendations

1. **Protect the core UK market:** Since the UK contributes the majority of revenue, maintaining customer satisfaction and product availability should be a priority.
2. **Investigate international opportunities:** Evaluate the Netherlands, EIRE, Germany and France using order volume, average order value, cancellation patterns and fulfilment costs.
3. **Focus on customer retention:** Develop retention campaigns for valuable repeat customers and targeted engagement for one-time customers.
4. **Monitor product cancellations:** Investigate unusual high-value cancellation records and products with elevated cancellation values.
5. **Improve cost data availability:** Obtain actual supplier costs for more products before making inventory or pricing decisions based on profitability.
6. **Monitor revenue concentration:** The business depends heavily on a relatively small proportion of customers and the UK market. Track these concentrations as potential commercial risks.

### 8. Data and Analytical Limitations

- The dataset does not contain actual supplier costs.
- The illustrative cost model covers only 20 products.
- Customer IDs are missing for approximately 25.16% of cleaned transaction rows.
- Cancellation records cannot automatically be interpreted as confirmed refunds or returned inventory.
- The dataset does not provide shipping costs, operating expenses, taxes, marketing spend or inventory levels.
- December 2011 is incomplete.
- Observed monthly revenue patterns do not establish seasonality or explain the causes of changes.

### 9. Conclusion

The analysis identified strong UK market concentration, substantial revenue contribution from a relatively small group of customers and products, and meaningful differences in international order value.

It also demonstrated the importance of cleaning transaction records and investigating unusual cancellations before interpreting business performance.

The profitability analysis provides an illustrative scenario for selected products, while highlighting the need for actual cost data before making company-wide profitability claims.

The project demonstrates practical data cleaning, SQL analysis, customer and product analytics, financial metric design and business interpretation.