
import pandas as pd
from pathlib import Path

# Load dataset
project_root = Path(__file__).resolve().parents[1]

file_path = project_root / "data" / "raw" / "SampleSuperstore.csv"

df = pd.read_csv(file_path, encoding="cp1252")

print("\n========== DATA QUALITY REPORT ==========\n")

# 1. Dataset dimensions
print("Dataset Shape:", df.shape)

# 2. Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 4. Data types
print("\nData Types:")
print(df.dtypes)

# 5. Numerical summary
print("\nNumerical Summary:")
print(df.describe())

# 6. Unique values
print("\nUnique Values:")
print(df.nunique())

# 7. Sales and profit validation
print("\nSales:")
print("Minimum:", df["Sales"].min())
print("Maximum:", df["Sales"].max())

print("\nProfit:")
print("Minimum:", df["Profit"].min())
print("Maximum:", df["Profit"].max())

print("\n========== REPORT COMPLETE ==========")
