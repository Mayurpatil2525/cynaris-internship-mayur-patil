
import pandas as pd
from pathlib import Path

# Dataset cha path
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "Sample - Superstore.csv"

# CSV file read karne
df = pd.read_csv(file_path, encoding="cp1252")

# First 5 rows
print("\n--- First 5 Rows ---")
print(df.head())

# Rows and Columns
print("\n--- Dataset Shape ---")
print(df.shape)

# Column names
print("\n--- Column Names ---")
print(df.columns.tolist())

# Dataset information
print("\n--- Dataset Information ---")
df.info()


# Check missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Check duplicate rows
print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())

# Total Sales
print("\n--- Total Sales ---")
print(round(df["Sales"].sum(), 2))

# Total Profit
print("\n--- Total Profit ---")
print(round(df["Profit"].sum(), 2))

