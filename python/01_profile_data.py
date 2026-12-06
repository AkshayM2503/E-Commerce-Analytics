
import pandas as pd

# Load original dataset
file_path = "data/raw/Online Retail.xlsx"

df = pd.read_excel(file_path)

# 1. Dataset dimensions
print("\n--- DATASET SHAPE ---")
print(df.shape)

# 2. Column names and data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 3. First five records
print("\n--- SAMPLE RECORDS ---")
print(df.head())

# 4. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 5. Duplicate records
print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

# 6. Numeric statistics
print("\n--- NUMERIC SUMMARY ---")
print(df.describe())

# 7. Unique values
print("\n--- UNIQUE COUNTS ---")
for col in df.columns:
    print(f"{col}: {df[col].nunique()}")

# 8. Invoice cancellation investigation
print("\n--- CANCELLATIONS ---")
print(
    df["InvoiceNo"].astype(str)
    .str.startswith("C", na=False)
    .value_counts()
)

# 9. Negative quantity investigation
print("\n--- NEGATIVE QUANTITIES ---")
print((df["Quantity"] < 0).sum())

# 10. Negative prices
print("\n--- NON-POSITIVE UNIT PRICES ---")
print((df["UnitPrice"] <= 0).sum())
