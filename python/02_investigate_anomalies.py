
import pandas as pd

df = pd.read_excel("data/raw/Online Retail.xlsx")

# 1. Inspect exact duplicate records
print("\n========== DUPLICATE INVESTIGATION ==========")

duplicates = df[df.duplicated(keep=False)].sort_values(
    ["InvoiceNo", "StockCode", "InvoiceDate"]
)

print("Rows involved in duplicate groups:", len(duplicates))
print(duplicates.head(15).to_string(index=False))

# 2. Check StockCode to Description mapping
print("\n========== PRODUCT MAPPING ==========")

product_mapping = (
    df.dropna(subset=["StockCode", "Description"])
    .groupby("StockCode")["Description"]
    .nunique()
)

print("StockCodes with multiple descriptions:",
      (product_mapping > 1).sum())

print(product_mapping[product_mapping > 1].head(20))

# 3. Cancellation and negative quantity overlap
print("\n========== TRANSACTION CLASSIFICATION ==========")

df["IsCancellation"] = (
    df["InvoiceNo"].astype(str).str.startswith("C")
)

df["IsNegativeQuantity"] = df["Quantity"] < 0
df["IsZeroQuantity"] = df["Quantity"] == 0
df["IsNegativePrice"] = df["UnitPrice"] < 0

print(pd.crosstab(
    df["IsCancellation"],
    df["IsNegativeQuantity"],
    margins=True
))

print("\nNegative quantity AND positive price:",
      ((df["Quantity"] < 0) & (df["UnitPrice"] > 0)).sum())

print("Positive quantity AND negative price:",
      ((df["Quantity"] > 0) & (df["UnitPrice"] < 0)).sum())

# 4. Investigate unit prices
print("\n========== PRICE INVESTIGATION ==========")

print("Zero prices:", (df["UnitPrice"] == 0).sum())
print("Negative prices:", (df["UnitPrice"] < 0).sum())

print("\nHighest 10 unit prices:")
print(df.nlargest(10, "UnitPrice")[
    ["InvoiceNo", "StockCode", "Description",
     "Quantity", "UnitPrice"]
].to_string(index=False))

print("\nLowest 10 unit prices:")
print(df.nsmallest(10, "UnitPrice")[
    ["InvoiceNo", "StockCode", "Description",
     "Quantity", "UnitPrice"]
].to_string(index=False))

# 5. Customer ID formatting
print("\n========== CUSTOMER ID INVESTIGATION ==========")

valid_ids = df["CustomerID"].dropna()

print("Missing IDs:", df["CustomerID"].isna().sum())
print("All non-missing IDs are whole numbers:",
      (valid_ids % 1 == 0).all())

print("Minimum CustomerID:", valid_ids.min())
print("Maximum CustomerID:", valid_ids.max())

# 6. Check zero quantity
print("\n========== ZERO QUANTITY ==========")
print("Zero quantity rows:", (df["Quantity"] == 0).sum())

# 7. Check country mapping per customer
print("\n========== CUSTOMER COUNTRY MAPPING ==========")

customer_country = (
    df.dropna(subset=["CustomerID"])
    .groupby("CustomerID")["Country"]
    .nunique()
)

print("Customers with multiple countries:",
      (customer_country > 1).sum())
