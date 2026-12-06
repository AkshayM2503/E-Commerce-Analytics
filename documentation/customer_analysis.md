# Customer Analysis — E-Commerce Analytics

## 1. Objective

The objective of customer analysis is to understand customer purchasing behaviour, identify high-value customers, measure repeat purchasing, evaluate revenue concentration and investigate geographic customer contribution.

The analysis uses the UCI Online Retail dataset, covering transactions from 1 December 2010 to 9 December 2011.

**Database:** `ecommerce_analytics`  
**Source table:** `online_retail_staging`  
**Analysis tool:** PostgreSQL  
**Currency:** GBP (£)

## 2. Analytical Scope

Customer-level calculations use records with a non-null `CustomerID`.

The analysis distinguishes between:

- Identifiable customers: records with a valid CustomerID.
- Merchandise sales: transactions classified as `Merchandise Sale`.
- Cancellations: transactions classified as `Cancellation`.
- Gross customer sales: positive merchandise-sale transaction value.
- Net merchandise sales: gross merchandise sales less recorded cancellation values.

Rows with missing CustomerID are excluded from customer-level calculations but remain part of overall sales and geographic reporting where applicable.

The analysis identifies 4,372 unique CustomerIDs in the complete cleaned dataset. Of these, 4,338 have at least one merchandise-sale record and form the primary customer population for repeat-purchase and customer-concentration analysis.

## 3. Customer Overview

### Business question
How many identifiable customers have purchased merchandise, and what is their total sales contribution?

### Results

| Metric | Result |
|---|---:|
| Identifiable customers with merchandise sales | 4,338 |
| Merchandise-sale invoice lines | 392,692 |
| Distinct merchandise-sale invoices | 18,532 |
| Gross merchandise sales | £8,887,208.89 |
| Average gross invoice value | £479.56 |

### Interpretation

The retailer has 4,338 identifiable customers with at least one merchandise-sale transaction.

These customers account for £8.89 million in gross merchandise sales.

The average gross invoice value is £479.56, calculated by dividing gross merchandise sales by the number of distinct merchandise-sale invoice numbers.

Invoice counts represent invoices containing merchandise-sale records. They are not confirmed completed-order counts because cancellation matching has not been fully established.

## 4. Repeat Customer Analysis

### Business question
How many identifiable customers purchased more than once?

### Results

| Metric | Result |
|---|---:|
| Total identifiable purchasing customers | 4,338 |
| Repeat customers | 2,845 |
| One-time customers | 1,493 |
| Repeat customer rate | 65.58% |
| Average merchandise-sale invoices per customer | 4.27 |

### Interpretation

Approximately 65.58% of identifiable purchasing customers made purchases across more than one merchandise-sale invoice.

The remaining 34.42% made purchases on only one merchandise-sale invoice.

This indicates that repeat purchasing is an important part of the retailer's customer activity.

The repeat-customer measure uses distinct merchandise-sale invoice numbers and is not cancellation-adjusted.

## 5. Top Customers by Gross Merchandise Sales

### Business question
Which identifiable customers contribute the highest gross merchandise sales?

### Top five customers

| Customer ID | Merchandise-sale invoices | Gross sales |
|---|---:|---:|
| 14646 | 73 | £280,206.02 |
| 18102 | 60 | £259,657.30 |
| 17450 | 46 | £194,390.79 |
| 16446 | 2 | £168,472.50 |
| 14911 | 201 | £143,711.17 |

### Interpretation

Customer 14646 has the highest gross merchandise sales, followed by customer 18102.

Customer 14911 has the highest purchase frequency among these five customers, with 201 merchandise-sale invoices.

However, gross sales alone can overstate customer contribution when associated cancellation transactions are present. Unusually large customer transactions were therefore investigated before producing the net-sales ranking.

## 6. Investigation of Unusual Customer Transactions

### Business question
Are unusually high customer sales associated with genuine retained merchandise transactions?

Two customers had unusually high sales associated with very large quantities.

### Customer 12346

| Transaction | Quantity | Value |
|---|---:|---:|
| Merchandise sale | +74,215 | £77,183.60 |
| Cancellation | -74,215 | -£77,183.60 |
| Net value | 0 | £0.00 |

Product: Medium Ceramic Top Storage Jar  
Sale invoice: 541431  
Cancellation invoice: C541433

The cancellation exactly offsets the merchandise sale.

### Customer 16446

| Transaction | Quantity | Value |
|---|---:|---:|
| Merchandise sale | +80,995 | £168,469.60 |
| Cancellation | -80,995 | -£168,469.60 |
| Net value | 0 | £0.00 |

Product: Paper Craft, Little Birdie  
Sale invoice: 581483  
Cancellation invoice: C581484

The cancellation exactly offsets the merchandise sale.

### Interpretation

These transactions explain why customers 12346 and 16446 appeared unusually high in the gross customer ranking.

The source transactions were retained. Their cancellation values were included in the cancellation-adjusted analysis rather than deleting the records.

## 7. Top Customers by Cancellation-Adjusted Merchandise Sales

### Business question
Which customers generate the highest merchandise sales after recorded cancellations are deducted?

### Top five customers

| Customer ID | Gross sales | Cancellation value | Net sales |
|---|---:|---:|---:|
| 14646 | £280,206.02 | £717.00 | £279,489.02 |
| 18102 | £259,657.30 | £3,218.81 | £256,438.49 |
| 17450 | £194,390.79 | £7,068.62 | £187,322.17 |
| 14911 | £143,711.17 | £11,252.44 | £132,458.73 |
| 12415 | £124,914.53 | £1,189.08 | £123,725.45 |

### Additional finding

Customer 16029 had gross merchandise sales of £80,850.84 and cancellation value of £27,682.15, resulting in net merchandise sales of £53,168.69.

### Interpretation

Customer 14646 remains the highest-value customer after cancellations are deducted.

Customer 16029 illustrates why cancellation-adjusted customer analysis is useful: a relatively high gross sales figure can be materially reduced by recorded cancellation transactions.

Net merchandise sales are transaction-value calculations, not verified cash receipts or accounting revenue.

## 8. Customer Revenue Concentration

### Business question
How dependent is the retailer on its highest-spending customers?

Customers with at least one merchandise-sale record were ranked by cancellation-adjusted merchandise sales and divided into ten approximately equal-sized groups using SQL `NTILE(10)`.

### Results

| Customer segment | Customers | Revenue contribution |
|---|---:|---:|
| Top 10% | 434 | 59.89% |
| Second decile | 434 | 13.77% |
| Third decile | 434 | 8.51% |
| Fourth decile | 434 | 5.75% |
| Fifth decile | 434 | 4.01% |
| Sixth decile | 434 | 2.95% |
| Seventh decile | 434 | 2.10% |
| Eighth decile | 434 | 1.54% |
| Ninth decile | 433 | 1.01% |
| Bottom 10% | 433 | 0.48% |

### Cumulative findings

| Customer segment | Cumulative revenue contribution |
|---|---:|
| Top 10% | 59.89% |
| Top 20% | 73.66% |
| Top 30% | 82.17% |
| Top 50% | 92.63% |
| Bottom 50% | 7.37% |

### Interpretation

The top 10% of identifiable purchasing customers contribute 59.89% of net merchandise sales.

The top 20% contribute 73.66%, while the bottom 50% contribute only 7.37%.

This indicates substantial customer revenue concentration.

Potential management actions include prioritising retention of high-value customers, monitoring changes in their purchasing activity and developing suitable repeat-purchase campaigns.

These figures measure revenue concentration, not customer profitability or lifetime value.

Customers with identical net sales may be separated across deciles by `NTILE(10)`.

## 9. Customer Purchase Frequency

### Business question
How much time typically passes between consecutive customer purchases?

Purchase intervals were calculated using the elapsed time between consecutive distinct merchandise-sale invoices for each identifiable customer.

### Results

| Metric | Result |
|---|---:|
| Repeat-purchase intervals | 14,194 |
| Customers with repeat purchases | 2,845 |
| Average interval | 39.97 days |
| Median interval | 21.92 days |

### Interpretation

The median purchase interval is approximately 22 days, compared with an average of approximately 40 days.

The difference suggests that some customers have much longer gaps between purchases, increasing the average.

This information could support customer-retention campaigns and purchase-timing analysis.

These historical intervals do not establish a guaranteed repurchase cycle.

## 10. Customer Performance by Country

### Business question
Which countries contribute the most identifiable-customer merchandise sales?

The analysis uses the country recorded on each transaction and includes identifiable customers only.

### Top five countries

| Country | Identifiable customers | Sale invoices | Net merchandise sales |
|---|---:|---:|---:|
| United Kingdom | 3,950 | 16,646 | £6,747,156.15 |
| Netherlands | 9 | 94 | £284,661.54 |
| EIRE | 3 | 260 | £250,001.78 |
| Germany | 95 | 457 | £221,509.47 |
| France | 87 | 389 | £196,626.05 |

### Interpretation

The United Kingdom is the dominant market, contributing approximately £6.75 million in identifiable-customer net merchandise sales.

The Netherlands and EIRE generate relatively high sales despite having very small identifiable customer counts.

Germany and France have larger identifiable customer bases, with 95 and 87 customers respectively.

High average sales per customer in markets with very few customers should be interpreted cautiously.

Country is a transaction-level attribute. A customer may appear in more than one country, so customer counts should not be summed across countries to calculate unique global customers.

## 11. Business Recommendations

Based on the observed customer patterns:

1. **Prioritise high-value customer retention.** The top 10% of customers contribute 59.89% of net identifiable-customer merchandise sales.
2. **Monitor repeat purchasing.** The repeat-customer rate is 65.58%, making repeat customer behaviour an important performance indicator.
3. **Investigate declining purchase activity.** The median gap between repeat purchases is approximately 22 days. This can be used as a starting point for further retention analysis, not as a fixed campaign trigger.
4. **Investigate cancellation-heavy customers.** Customer-level cancellation values can materially affect gross sales rankings.
5. **Evaluate international markets carefully.** Some countries have high sales relative to a very small customer base. Further investigation is needed before making expansion decisions.

## 12. Limitations and Assumptions

- Customer-level analysis excludes records with missing CustomerID.
- The complete dataset contains 4,372 unique CustomerIDs, but the main purchasing-customer population contains 4,338 customers with at least one merchandise-sale record.
- Merchandise-sale invoice counts are not necessarily completed-order counts.
- Recorded cancellations are deducted at customer level but are not necessarily matched to original sales.
- Cancellation values are not automatically equivalent to cash refunds.
- Country is associated with transactions rather than permanently assigned to customers.
- The analysis covers a limited historical period and does not establish current customer behaviour.
- Actual customer acquisition costs, marketing attribution and product costs are unavailable.
- Customer profitability and customer lifetime value cannot be reliably calculated from the available fields.

## 13. Conclusion

The customer analysis identifies a relatively concentrated customer revenue structure, with the highest-spending 10% contributing 59.89% of cancellation-adjusted identifiable-customer merchandise sales.

Repeat purchasing is significant, with 65.58% of identifiable purchasing customers appearing on multiple merchandise-sale invoices.

The analysis also identifies unusual high-value transactions that were fully offset by cancellations, demonstrating the importance of investigating gross sales before interpreting customer contribution.

These findings provide a foundation for customer retention, revenue concentration monitoring and further geographic analysis.