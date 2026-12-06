# E-Commerce Analytics — Data Dictionary

## Dataset Overview

| Attribute | Details |
|---|---|
| Source | UCI Online Retail Dataset |
| Original records | 541,909 |
| Processed records | 536,641 |
| Original columns | 8 |
| Processed columns | 12 |
| Duplicate occurrences removed | 5,268 |
| Date range | 1 December 2010 – 9 December 2011 |

## Column Definitions

| Column | Data Type | Description | Role |
|---|---|---|---|
| InvoiceNo | String | Unique invoice identifier. Prefix C indicates a cancellation; prefix A identifies financial adjustments in this dataset. | Transaction identifier |
| StockCode | String | Product or stock identifier. | Product identifier |
| Description | String | Original product description from the source dataset. | Source attribute |
| Quantity | Integer | Number of units recorded on the invoice line. Negative values require separate classification. | Measure |
| InvoiceDate | Datetime | Date and time when the transaction was recorded. | Date attribute |
| UnitPrice | Float | Unit price recorded in the source dataset, in GBP. | Measure |
| CustomerID | Nullable Integer | Customer identifier. Missing values represent transactions without an identifiable customer. | Customer identifier |
| Country | String | Country associated with the transaction. | Geographic attribute |
| TransactionType | String | Classification assigned during cleaning: Merchandise Sale, Cancellation, Negative Quantity - Review, Zero-Priced Transaction, or Financial Adjustment. | Classification |
| LineAmount | Float | Quantity multiplied by UnitPrice. Represents the signed value of the invoice line. | Calculated measure |
| StandardDescription | String | Standardised product description selected using the most frequent meaningful description for each StockCode. | Standardised attribute |
| CustomerIDStatus | String | Indicates whether the transaction has an identifiable CustomerID or an unknown customer. | Data quality attribute |

## Transaction Classification

| Transaction Type | Definition |
|---|---|
| Merchandise Sale | Positive quantity and positive unit price, excluding cancellation and adjustment records. |
| Cancellation | Invoice number begins with C. |
| Negative Quantity - Review | Negative quantity without a C or A invoice prefix; not assumed to be a confirmed return. |
| Zero-Priced Transaction | Zero unit price and non-negative quantity. |
| Financial Adjustment | Invoice number begins with A or unit price is negative. |

## Data Quality Notes

- Exact duplicate rows were removed from the processed dataset.
- Original descriptions were retained alongside standardised descriptions.
- Missing CustomerID values were retained and classified as Unknown Customer.
- Missing descriptions were retained; standardised descriptions use an Unknown product description label where no meaningful description was available.
- Zero-priced transactions were retained separately.
- Negative-quantity records without a cancellation prefix were retained for review.
- Financial adjustments were separated from merchandise sales.
- The raw source dataset was preserved without modification.

## Financial Interpretation

- Gross merchandise sales are calculated using records classified as Merchandise Sale.
- Cancellation values are reported separately.
- Financial adjustments are excluded from merchandise sales.
- Negative Quantity - Review records are not treated as confirmed returns.
- Product costs will be based on illustrative assumptions in a separate reference table. They are not actual supplier costs.
