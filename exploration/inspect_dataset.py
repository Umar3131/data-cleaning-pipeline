from pathlib import Path
from time import perf_counter

import pandas as pd


# Define dataset path
DATA_PATH = Path("data/raw/online_retail.xlsx")

# Verify dataset exists
if not DATA_PATH.is_file():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

# Measure loading time
start_time = perf_counter()

# Load dataset
df = pd.read_excel(DATA_PATH, engine="openpyxl")

# Calculate loading time
loading_time = perf_counter() - start_time

# Display basic information
print("Dataset loaded successfully!")
print(f"Loading time: {loading_time:.2f} seconds")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

# Calculate DataFrame memory usage
memory_mb = df.memory_usage(deep=True).sum() / (1024 ** 2)

print(f"DataFrame memory usage: {memory_mb:.2f} MB")

# Display first five records
print("\nFirst five records:")
print(df.head())

# Display dataset information
print("\nDataset information:")
df.info()

# Missing value analysis
print("\nMissing Value Analysis:")
missing_count = df.isna().sum()
missing_percentage = (missing_count / len(df)) * 100

missing_summary = pd.DataFrame({
    "Missing Count": missing_count,
    "Missing Percentage": missing_percentage.round(2)
})

print(missing_summary)

# Duplicate record analysis
print("\nDuplicate Record Analysis:")

duplicate_count = df.duplicated().sum()
duplicate_percentage = (duplicate_count / len(df)) * 100

print(f"Duplicate records: {duplicate_count:,}")
print(f"Duplicate percentage: {duplicate_percentage:.2f}%")

# Numerical data analysis
print("\nNumerical Data Summary:")
print(df[["Quantity", "UnitPrice"]].describe())

# Business rule inspection
print("\nBusiness Rule Inspection:")

negative_quantity = (df["Quantity"] < 0).sum()
zero_quantity = (df["Quantity"] == 0).sum()

negative_price = (df["UnitPrice"] < 0).sum()
zero_price = (df["UnitPrice"] == 0).sum()

print(f"Negative quantities: {negative_quantity:,}")
print(f"Zero quantities: {zero_quantity:,}")
print(f"Negative prices: {negative_price:,}")
print(f"Zero prices: {zero_price:,}")

# Categorical data analysis
print("\nCategorical Data Analysis:")

print(f"Unique invoices: {df['InvoiceNo'].nunique():,}")
print(f"Unique products: {df['StockCode'].nunique():,}")
print(f"Unique customers: {df['CustomerID'].nunique():,}")
print(f"Unique countries: {df['Country'].nunique():,}")

print("\nTop 10 Countries:")
print(df["Country"].value_counts().head(10))

# Date range analysis
print("\nTransaction Date Range:")

print(f"Earliest transaction: {df['InvoiceDate'].min()}")
print(f"Latest transaction: {df['InvoiceDate'].max()}")


# Cancellation analysis
print("\nCancellation Analysis:")

cancellation_mask = (
    df["InvoiceNo"]
    .astype("string")
    .str.startswith("C", na=False)
)

print(f"Cancellation records: {cancellation_mask.sum():,}")

print(
    f"Negative quantities in cancellations: "
    f"{(cancellation_mask & (df['Quantity'] < 0)).sum():,}"
)

print(
    f"Negative quantities outside cancellations: "
    f"{(~cancellation_mask & (df['Quantity'] < 0)).sum():,}"
)

# Price investigation
print("\nNegative Price Records:")

print(
    df[df["UnitPrice"] < 0].to_string(index=False)
)

print("\nSample Zero Price Records:")

print(
    df[df["UnitPrice"] == 0].head(10).to_string(index=False)
)

# Extreme quantity investigation
print("\nFive Largest Quantities:")

print(
    df.nlargest(5, "Quantity").to_string(index=False)
)

print("\nFive Smallest Quantities:")

print(
    df.nsmallest(5, "Quantity").to_string(index=False)
)

# Missing value investigation
print("\nSample Missing Customer IDs:")

print(
    df[df["CustomerID"].isna()]
    .head(10)
    .to_string(index=False)
)

print("\nSample Missing Descriptions:")

print(
    df[df["Description"].isna()]
    .head(10)
    .to_string(index=False)
)