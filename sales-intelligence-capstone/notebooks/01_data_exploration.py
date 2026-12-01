
import pandas as pd

# Load Superstore Dataset
file_path = "data/Sample - Superstore.csv"

df = pd.read_csv(file_path, encoding="latin1")

# Display basic information
print("Dataset Shape:")
print(df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()


# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Check Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Check Duplicate Row IDs
print("\nDuplicate Row IDs:")
print(df["Row ID"].duplicated().sum())

# Statistical Summary
print("\nStatistical Summary:")
print(df[["Sales", "Quantity", "Discount", "Profit"]].describe())


# Convert date columns into datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%m/%d/%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%m/%d/%Y"
)

# Create new useful columns
df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.month
df["Order Month Name"] = df["Order Date"].dt.month_name()

# Calculate shipping duration
df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

# Display cleaned data
print("\nDate Conversion Successful!")

print("\nUpdated Data Types:")
print(df[["Order Date", "Ship Date"]].dtypes)

print("\nNew Columns:")
print(df[[
    "Order Year",
    "Order Month",
    "Order Month Name",
    "Shipping Days"
]].head())

# Save cleaned dataset
df.to_csv("data/cleaned_superstore.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")
