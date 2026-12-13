
import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]

file_path = (
    project_root / "data" / "processed" / "superstore_cleaned.csv"
)

df = pd.read_csv(file_path)

print("CLEANED DATA VALIDATION")
print("======================")

print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nMissing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())

print("\nNegative Profit Records:")
print((df["Profit"] < 0).sum())

print("\nLoss-making Sales:")
print(df.loc[df["Profit"] < 0, "Sales"].sum())

print("\nTotal Sales:", round(df["Sales"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))

print("\nValidation Complete!")
