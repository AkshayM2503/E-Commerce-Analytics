
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = PROJECT_DIR / "data" / "raw" / "Online Retail.xlsx"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. LOAD RAW DATA
# --------------------------------------------------

df = pd.read_excel(RAW_FILE)

original_columns = df.columns.tolist()

print("Original dataset shape:", df.shape)

# --------------------------------------------------
# 3. STANDARDIZE DATA TYPES
# --------------------------------------------------

# Identifiers are categorical values, not numeric measures
df["InvoiceNo"] = df["InvoiceNo"].astype("string").str.strip()
df["StockCode"] = df["StockCode"].astype("string").str.strip()

# Description and country are text
df["Description"] = df["Description"].astype("string").str.strip()
df["Country"] = df["Country"].astype("string").str.strip()

# CustomerID: nullable integer, preserving missing values
df["CustomerID"] = pd.to_numeric(
    df["CustomerID"], errors="coerce"
).astype("Int64")

# Numeric transaction fields
df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"], errors="coerce"
)

# Ensure dates are datetime
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"], errors="coerce"
)

# --------------------------------------------------
# 4. REMOVE EXACT FULL-ROW DUPLICATES
# --------------------------------------------------

rows_before = len(df)

duplicate_mask = df.duplicated(
    subset=original_columns,
    keep="first"
)

duplicate_rows = df.loc[duplicate_mask].copy()

duplicate_count = int(duplicate_mask.sum())

# Calculate signed transaction amount of removed rows
duplicate_amount = (
    duplicate_rows["Quantity"] *
    duplicate_rows["UnitPrice"]
).sum()

df = df.loc[~duplicate_mask].copy()

print("\nDUPLICATE REMOVAL")
print("-----------------")
print("Rows before:", rows_before)
print("Exact duplicates removed:", duplicate_count)
print("Rows after:", len(df))
print("Signed value of removed rows: £", round(duplicate_amount, 2))

# --------------------------------------------------
# 5. CREATE TRANSACTION CLASSIFICATION
# --------------------------------------------------

invoice_prefix = df["InvoiceNo"].str[0].str.upper()

conditions = [
    invoice_prefix.eq("C"),

    invoice_prefix.eq("A"),

    df["UnitPrice"].lt(0),

    df["Quantity"].lt(0),

    df["UnitPrice"].eq(0),

    df["Quantity"].gt(0) & df["UnitPrice"].gt(0)
]

categories = [
    "Cancellation",
    "Financial Adjustment",
    "Financial Adjustment",
    "Negative Quantity - Review",
    "Zero-Priced Transaction",
    "Merchandise Sale"
]

df["TransactionType"] = pd.Series(
    pd.NA, index=df.index, dtype="string"
)

df.loc[:, "TransactionType"] = pd.Series(
    pd.NA, index=df.index, dtype="string"
)

df.loc[:, "TransactionType"] = pd.Series(
    pd.NA, index=df.index, dtype="string"
)

import numpy as np

df["TransactionType"] = np.select(
    conditions,
    categories,
    default="Other - Review"
)

# --------------------------------------------------
# 6. CREATE LINE AMOUNT
# --------------------------------------------------

df["LineAmount"] = df["Quantity"] * df["UnitPrice"]


# --------------------------------------------------
# 6A. TRANSACTION CLASSIFICATION AUDIT
# --------------------------------------------------

print("\nTRANSACTION CLASSIFICATION AUDIT")
print("--------------------------------")

# Check zero-priced records
print("\nZero UnitPrice rows:", (df["UnitPrice"] == 0).sum())

print(
    "Zero-priced rows with negative quantity:",
    ((df["UnitPrice"] == 0) & (df["Quantity"] < 0)).sum()
)

print(
    "Zero-priced rows with positive quantity:",
    ((df["UnitPrice"] == 0) & (df["Quantity"] > 0)).sum()
)

# Check negative quantities
print(
    "\nNegative quantity rows:",
    (df["Quantity"] < 0).sum()
)

print(
    "Negative quantity rows with C prefix:",
    (
        (df["Quantity"] < 0) &
        (df["InvoiceNo"].str.startswith("C"))
    ).sum()
)

print(
    "Negative quantity rows without C prefix:",
    (
        (df["Quantity"] < 0) &
        (~df["InvoiceNo"].str.startswith("C"))
    ).sum()
)

# Check financial adjustments
print("\nFinancial adjustment records:")
print(
    df.loc[
        df["TransactionType"] == "Financial Adjustment",
        ["InvoiceNo", "StockCode", "Description",
         "Quantity", "UnitPrice", "LineAmount"]
    ].to_string(index=False)
)

# Check for unclassified records
print(
    "\nOther/review records:",
    (df["TransactionType"] == "Other - Review").sum()
)

# Cross-check transaction types against price and quantity
print("\nTransaction type vs quantity sign:")
print(
    pd.crosstab(
        df["TransactionType"],
        df["Quantity"] < 0
    )
)


# --------------------------------------------------
# 6B. PRODUCT DESCRIPTION STANDARDIZATION
# --------------------------------------------------

# Descriptions that are operational notes rather than product names.
# Keep the original values in the Description column.
operational_pattern = (
    r"wrongly|wrong|found|dotcom|adjustment|"
    r"marked|coded|in box|^\s*check\s*$"
)

# Exclude operational notes when selecting standard product names
meaningful_descriptions = df.loc[
    df["Description"].notna()
    & ~df["Description"].str.contains(
        operational_pattern,
        case=False,
        regex=True,
        na=False
    )
].copy()

# Count each description for each StockCode
description_counts = (
    meaningful_descriptions
    .groupby(["StockCode", "Description"], sort=False)
    .size()
    .reset_index(name="Occurrences")
)

# Select the most frequently occurring meaningful description
# for each StockCode
standard_descriptions = (
    description_counts
    .sort_values(
        ["StockCode", "Occurrences", "Description"],
        ascending=[True, False, True]
    )
    .drop_duplicates(subset=["StockCode"], keep="first")
    [["StockCode", "Description"]]
    .rename(columns={"Description": "StandardDescription"})
)

# Map the standard product description onto every transaction
description_map = standard_descriptions.set_index(
    "StockCode"
)["StandardDescription"]

df["StandardDescription"] = df["StockCode"].map(description_map)

# Products with no meaningful description available
df["StandardDescription"] = (
    df["StandardDescription"]
    .fillna("Unknown product description")
)

# --------------------------------------------------
# 6C. PRODUCT STANDARDIZATION AUDIT
# --------------------------------------------------

print("\nPRODUCT STANDARDIZATION AUDIT")
print("--------------------------------")

print(
    "Unique StockCodes:",
    df["StockCode"].nunique()
)

print(
    "StockCodes with multiple raw descriptions:",
    df.groupby("StockCode")["Description"].nunique().gt(1).sum()
)

print(
    "StockCodes without a meaningful description:",
    (df["StandardDescription"] == "Unknown product description")
    .groupby(df["StockCode"]).any().sum()
)

print("\nExamples of standardized descriptions:")

print(
    df.loc[
        df["StockCode"].isin(["20713", "20665", "10080"]),
        ["StockCode", "Description", "StandardDescription"]
    ]
    .drop_duplicates()
    .sort_values("StockCode")
    .to_string(index=False)
)

print(
    "\nRows with missing original descriptions:",
    df["Description"].isna().sum()
)

print(
    "Rows with unknown standardized descriptions:",
    (df["StandardDescription"] == "Unknown product description").sum()
)


# --------------------------------------------------
# 6D. INVESTIGATE UNKNOWN PRODUCT DESCRIPTIONS
# --------------------------------------------------

unknown_codes = (
    df.loc[
        df["StandardDescription"] == "Unknown product description",
        "StockCode"
    ]
    .drop_duplicates()
)

unknown_products = (
    df[df["StockCode"].isin(unknown_codes)]
    .groupby("StockCode")
    .agg(
        TotalRows=("InvoiceNo", "size"),
        OriginalDescriptions=(
            "Description",
            lambda x: ", ".join(
                sorted(x.dropna().astype(str).unique())
            ) if x.notna().any() else "No description available"
        ),
        TotalQuantity=("Quantity", "sum"),
        TotalValue=("LineAmount", "sum"),
        TransactionTypes=(
            "TransactionType",
            lambda x: ", ".join(sorted(x.unique()))
        )
    )
    .reset_index()
)

print("\nUNKNOWN PRODUCT INVESTIGATION")
print("--------------------------------")
print("Unknown StockCodes:", len(unknown_products))
print("Rows affected:", unknown_products["TotalRows"].sum())

print("\nFirst 30 unknown products:")
print(
    unknown_products.head(30).to_string(index=False)
)

print("\nUnknown products by transaction type:")
print(
    df[df["StockCode"].isin(unknown_codes)]
    ["TransactionType"]
    .value_counts()
)

# Save the investigation for review
unknown_products.to_csv(
    PROCESSED_DIR / "unknown_product_investigation.csv",
    index=False,
    encoding="utf-8-sig"
)


# --------------------------------------------------
# 6D. CUSTOMER DATA QUALITY
# --------------------------------------------------

# Preserve missing CustomerIDs.
# Do not invent customer identities.

df["CustomerIDStatus"] = df["CustomerID"].apply(
    lambda x: "Identified Customer"
    if pd.notna(x)
    else "Unknown Customer"
)

total_rows = len(df)

missing_customer_rows = df["CustomerID"].isna().sum()
identified_customer_rows = df["CustomerID"].notna().sum()

unique_customers = df["CustomerID"].nunique()

missing_percentage = (
    missing_customer_rows / total_rows
) * 100

print("\nCUSTOMER DATA QUALITY AUDIT")
print("--------------------------------")

print("Total transaction rows:", total_rows)

print("Rows with identified customers:", identified_customer_rows)

print("Rows with missing CustomerID:", missing_customer_rows)

print("Missing CustomerID percentage:",
      round(missing_percentage, 2), "%")

print("Unique identifiable customers:", unique_customers)

print("\nCustomer identification status:")
print(df["CustomerIDStatus"].value_counts())

# Check that identified CustomerIDs are whole numbers
valid_ids = df["CustomerID"].dropna()

print(
    "\nAll identified CustomerIDs are integers:",
    (valid_ids % 1 == 0).all()
)

# Check CustomerID range
print("Minimum CustomerID:", valid_ids.min())
print("Maximum CustomerID:", valid_ids.max())


# --------------------------------------------------
# 7. INITIAL QUALITY REPORT
# --------------------------------------------------

print("\nCLEANED DATA OVERVIEW")
print("---------------------")
print("Final shape:", df.shape)

print("\nTransaction classification:")
print(df["TransactionType"].value_counts(dropna=False))

print("\nMissing values:")
print(df.isna().sum())

print("\nDate range:")
print(df["InvoiceDate"].min(), "to", df["InvoiceDate"].max())

print("\nTotal signed transaction amount:")
print("£", round(df["LineAmount"].sum(), 2))

# --------------------------------------------------
# 8. FINAL DATA QUALITY VALIDATION
# --------------------------------------------------

print("\nFINAL DATA QUALITY VALIDATION")
print("--------------------------------")

# 1. Confirm duplicate removal
print("Remaining exact duplicates:",
      df[original_columns].duplicated().sum())

# 2. Confirm transaction classification
print("\nTransaction classification:")
print(df["TransactionType"].value_counts())

print("\nTotal classified rows:",
      df["TransactionType"].count())

# 3. Check missing values
print("\nMissing values:")
print(df[["InvoiceNo", "StockCode", "Description",
          "CustomerID", "InvoiceDate", "Country"]].isna().sum())

# 4. Check financial values
print("\nFinancial validation:")
print("Total signed transaction value: £",
      round(df["LineAmount"].sum(), 2))

print("Merchandise sales value: £",
      round(
          df.loc[
              df["TransactionType"] == "Merchandise Sale",
              "LineAmount"
          ].sum(), 2
      ))

# 5. Check invalid values
print("\nInvalid value checks:")
print("Missing InvoiceNo:", df["InvoiceNo"].isna().sum())
print("Missing StockCode:", df["StockCode"].isna().sum())
print("Missing InvoiceDate:", df["InvoiceDate"].isna().sum())
print("Negative UnitPrice in merchandise sales:",
      ((df["TransactionType"] == "Merchandise Sale") &
       (df["UnitPrice"] < 0)).sum())

print("\nFinal row count:", len(df))

# --------------------------------------------------
# 9. TRANSACTION VALUE RECONCILIATION
# --------------------------------------------------

print("\nTRANSACTION VALUE RECONCILIATION")
print("--------------------------------")

reconciliation = (
    df.groupby("TransactionType")
    .agg(
        RecordCount=("LineAmount", "count"),
        TotalValue=("LineAmount", "sum")
    )
    .reset_index()
)

print(reconciliation.to_string(index=False))

print("\nReconciliation total: £",
      round(reconciliation["TotalValue"].sum(), 2))

print("Merchandise sales before cancellations: £",
      round(
          df.loc[
              df["TransactionType"] == "Merchandise Sale",
              "LineAmount"
          ].sum(), 2
      ))

# --------------------------------------------------
# 10. EXPORT CLEANED DATA
# --------------------------------------------------

output_path = (
    "data/processed/online_retail_stage1.csv"
)

df.to_csv(output_path, index=False)

print("\nCleaned dataset exported successfully!")
print("File:", output_path)
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("\nFINAL DATASET COLUMNS")
print(df.columns.tolist())
print("\nFINAL DATASET DATA TYPES")
print(df.dtypes)