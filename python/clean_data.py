
import pandas as pd
from pathlib import Path

# Project directory
project_root = Path(__file__).resolve().parents[1]

# Input and output paths
input_path = project_root / "data" / "raw" / "SampleSuperstore.csv"
output_path = project_root / "data" / "processed" / "superstore_cleaned.csv"

# Load raw data
df = pd.read_csv(input_path, encoding="cp1252")

print("Starting Data Cleaning...")

# 1. Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# 2. Create delivery duration
df["Delivery Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

# 3. Convert Postal Code to string
df["Postal Code"] = df["Postal Code"].astype(str)

# 4. Create profit margin
df["Profit Margin"] = (
    df["Profit"] / df["Sales"] * 100
)

# 5. Validate data
print("\nDate Types:")
print(df[["Order Date", "Ship Date"]].dtypes)

print("\nDelivery Days Summary:")
print(df["Delivery Days"].describe())

print("\nProfit Margin Summary:")
print(df["Profit Margin"].describe())

# 6. Save cleaned data
df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Location:", output_path)
print("Final shape:", df.shape)
