
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL
from getpass import getpass

project_root = Path(__file__).resolve().parents[1]

csv_path = project_root / "data" / "processed" / "superstore_cleaned.csv"

# Read cleaned dataset
df = pd.read_csv(csv_path)

# Convert column names to PostgreSQL-friendly names
df.columns = [
    col.strip().lower().replace(" ", "_")
    for col in df.columns
]

# PostgreSQL connection details
password = getpass("Enter PostgreSQL password: ")

connection_url = URL.create(
    "postgresql+psycopg",
    username="postgres",
    password=password,
    host="localhost",
    port=5432,
    database="retail_analytics"
)

engine = create_engine(connection_url)

# Load data into PostgreSQL
df.to_sql(
    "superstore",
    engine,
    schema="public",
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Dataset successfully loaded!")
print("Rows imported:", len(df))

engine.dispose()
