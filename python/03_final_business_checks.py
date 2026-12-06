
import pandas as pd

df = pd.read_excel("data/raw/Online Retail.xlsx")

# A. Investigate non-cancellation negative quantities
print("\n========== NON-CANCELLATION NEGATIVE QUANTITIES ==========")

returns = df[
    (df["Quantity"] < 0) &
    (~df["InvoiceNo"].astype(str).str.startswith("C"))
]

print("Record count:", len(returns))
print(returns.head(20).to_string(index=False))

# B. Investigate invoice prefixes
print("\n========== INVOICE PREFIXES ==========")

df["InvoicePrefix"] = (
    df["InvoiceNo"].astype(str).str[0]
)

print(df["InvoicePrefix"].value_counts())

# Inspect non-standard prefixes
print("\nNon-standard invoice records:")
print(
    df[df["InvoicePrefix"].isin(["A", "C"])]
    [["InvoiceNo", "StockCode", "Description",
      "Quantity", "UnitPrice"]]
    .head(20)
    .to_string(index=False)
)

# C. Product description variations
print("\n========== PRODUCT DESCRIPTION VARIATIONS ==========")


# Standardize StockCode to string for grouping
df["StockCode"] = df["StockCode"].astype("string")

description_variations = (
    df.dropna(subset=["Description"])
    .groupby(["StockCode", "Description"], sort=False)
    .size()
    .reset_index(name="Occurrences")
)

print(
    description_variations[
        description_variations["StockCode"].isin(
            ["20713", "20665", "10080"]
        )
    ].to_string(index=False)
)


# D. Zero-priced transactions
print("\n========== ZERO-PRICED TRANSACTIONS ==========")

zero_price = df[df["UnitPrice"] == 0]

print("Total:", len(zero_price))
print("\nTop zero-price products:")
print(
    zero_price["StockCode"]
    .value_counts()
    .head(15)
)

# E. Customers associated with multiple countries
print("\n========== MULTI-COUNTRY CUSTOMERS ==========")

multi_country_ids = (
    df.dropna(subset=["CustomerID"])
    .groupby("CustomerID")["Country"]
    .nunique()
)

multi_country_ids = multi_country_ids[
    multi_country_ids > 1
].index

print(
    df[df["CustomerID"].isin(multi_country_ids)]
    [["CustomerID", "Country"]]
    .drop_duplicates()
    .sort_values("CustomerID")
    .to_string(index=False)
)

# F. Financial impact of exact duplicate candidates
print("\n========== DUPLICATE FINANCIAL IMPACT ==========")

df["LineAmount"] = df["Quantity"] * df["UnitPrice"]

duplicate_mask = df.duplicated(keep="first")

print("Exact duplicate occurrences:", duplicate_mask.sum())
print(
    "Potential duplicate amount:",
    round(df.loc[duplicate_mask, "LineAmount"].sum(), 2)
)

print(
    "Original signed transaction amount:",
    round(df["LineAmount"].sum(), 2)
)
