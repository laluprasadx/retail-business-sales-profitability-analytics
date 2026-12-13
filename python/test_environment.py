
import pandas as pd

# Sample retail sales data
data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor"],
    "Sales": [1200, 150, 300, 800],
    "Profit": [200, 50, 75, 120]
}

# Create a DataFrame
df = pd.DataFrame(data)

# Calculate profit margin
df["Profit_Margin"] = (df["Profit"] / df["Sales"]) * 100

print("RETAIL SALES ANALYSIS")
print("====================")
print(df)

print("\nTotal Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Overall Profit Margin:", round(
    df["Profit"].sum() / df["Sales"].sum() * 100, 2
), "%")
