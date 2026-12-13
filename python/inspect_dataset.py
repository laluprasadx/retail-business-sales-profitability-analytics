
import pandas as pd
from pathlib import Path

# Locate project directory
project_root = Path(__file__).resolve().parents[1]

# Dataset location
file_path = project_root / "data" / "raw" / "SampleSuperstore.csv"

# Load dataset
#df = pd.read_csv(file_path)
df = pd.read_csv(file_path, encoding="cp1252")

# Dataset overview
print("\nDATASET OVERVIEW")
print("================")

print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nFIRST 5 RECORDS")
print(df.head())

print("\nDATA TYPES")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())
