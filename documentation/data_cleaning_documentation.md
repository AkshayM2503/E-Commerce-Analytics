# E-Commerce Analytics — Data Cleaning Documentation

## 1. Project and Source

| Attribute | Details |
|---|---|
| Dataset | UCI Online Retail |
| Source records | 541,909 |
| Processed records | 536,641 |
| Source columns | 8 |
| Processed columns | 12 |
| Reporting currency | GBP (£) |
| Source date range | 1 December 2010 – 9 December 2011 |

The objective of cleaning was to prepare a reliable invoice-line dataset for sales, customer, product, geographic and scenario-based profitability analysis.

## 2. Cleaning Operations

### 2.1 Data Type Standardisation

- Converted invoice numbers, stock codes, descriptions and country names to string types.
- Converted CustomerID to nullable integer (`Int64`) because customer identifiers are whole numbers and may be missing.
- Converted Quantity and UnitPrice to numeric types.
- Converted InvoiceDate to datetime.
- Preserved StockCode as a string identifier rather than treating it as a numeric measure.

### 2.2 Duplicate Removal

- Identified 5,268 exact duplicate occurrences.
- Removed exact duplicate rows based on the original source columns.
- Retained rows that shared an invoice and stock code but had different quantities or other values.
- Preserved the raw source file unchanged.

| Metric | Value |
|---|---:|
| Rows before removal | 541,909 |
| Exact duplicate occurrences removed | 5,268 |
| Rows after removal | 536,641 |
| Remaining exact duplicates | 0 |
| Signed value associated with removed rows | £21,740.98 |

### 2.3 Missing Values

| Column | Missing records after cleaning |
|---|---:|
| Description | 1,454 |
| CustomerID | 135,037 |

- Transactions with missing CustomerID were retained.
- Missing CustomerID records were classified as `Unknown Customer`.
- These records remain eligible for overall sales analysis but are excluded from identifiable-customer metrics.
- Missing descriptions were retained rather than deleting their transactions.

### 2.4 Product Description Standardisation

- Identified StockCodes associated with multiple descriptions.
- Selected the most frequent meaningful description for each StockCode.
- Excluded operational notes such as correction comments when selecting the standard description.
- Retained the original Description column.
- Created a separate StandardDescription column.
- Used `Unknown product description` when no meaningful description was available.

Final audit:
- Unique StockCodes: 4,070
- StockCodes with multiple raw descriptions after duplicate removal: 647
- StockCodes without a meaningful description: 129
- Rows with unknown standardised descriptions: 1,951

### 2.5 Transaction Classification

Each invoice line was assigned a TransactionType.

| Transaction Type | Records | Treatment |
|---|---:|---|
| Merchandise Sale | 524,877 | Included in gross merchandise sales |
| Cancellation | 9,251 | Reported separately |
| Negative Quantity - Review | 1,336 | Retained for investigation |
| Zero-Priced Transaction | 1,174 | Retained separately |
| Financial Adjustment | 3 | Excluded from merchandise sales |

Classification rules:
1. Invoice numbers beginning with C were classified as cancellations.
2. Invoice numbers beginning with A were classified as financial adjustments.
3. Negative unit prices were classified as financial adjustments.
4. Negative quantities not already classified as cancellations or adjustments were classified as `Negative Quantity - Review`.
5. Zero-priced records with non-negative quantities were classified as zero-priced transactions.
6. Positive quantities with positive unit prices were classified as merchandise sales.

Negative-quantity records without a cancellation prefix were not automatically treated as confirmed returns.

### 2.6 Financial Calculations

Created the calculated column:

`LineAmount = Quantity × UnitPrice`

This preserves the signed value of each invoice line.

## 3. Financial Reconciliation

| Transaction Type | Total Value |
|---|---:|
| Merchandise Sale | £10,631,048.74 |
| Cancellation | -£893,979.73 |
| Financial Adjustment | -£11,062.06 |
| Negative Quantity - Review | £0.00 |
| Zero-Priced Transaction | £0.00 |
| **Total signed transaction value** | **£9,726,006.95** |

The total signed transaction value reconciles to the sum of all retained invoice-line amounts.

Gross merchandise sales are reported separately from cancellations and financial adjustments. Cancellation values are not assumed to represent confirmed cash refunds.

## 4. Final Data Quality Validation

| Validation | Result |
|---|---|
| Final row count | 536,641 |
| Classified rows | 536,641 |
| Remaining exact duplicates | 0 |
| Missing InvoiceNo | 0 |
| Missing StockCode | 0 |
| Missing InvoiceDate | 0 |
| Negative UnitPrice in merchandise sales | 0 |
| Financial reconciliation | Passed |

## 5. Known Limitations

- CustomerID is missing for 25.16% of processed rows.
- Some product descriptions are missing or could not be standardised.
- Negative-quantity records without a cancellation prefix require further investigation.
- Cancellation records are not proof of completed cash refunds.
- The source dataset does not provide actual supplier costs.
- Profitability analysis will therefore use clearly labelled illustrative unit-cost assumptions.
- The resulting gross profit and gross margin will be estimates, not actual accounting results.

## 6. Output

**Processed dataset:** `data/processed/online_retail_stage1.csv`

The original source dataset remains unchanged in `data/raw/`.

The processed dataset is intended for subsequent SQL analysis, dimensional modelling and dashboard development.