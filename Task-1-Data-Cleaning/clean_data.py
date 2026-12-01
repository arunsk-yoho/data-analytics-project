import pandas as pd
import os

# Load dataset
input_file = "data/customer_sales.csv"

df = pd.read_csv(input_file)

print("Original Dataset:")
print(df)

# Remove extra spaces from text columns
for column in df.select_dtypes(include=["object", "str"]).columns:
    df[column] = df[column].str.strip()

# Standardize text
df["Customer_Name"] = df["Customer_Name"].str.title()
df["City"] = df["City"].str.title()
df["Gender"] = df["Gender"].str.title()
df["Product"] = df["Product"].str.title()

# Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())

# Remove duplicate records
df = df.drop_duplicates()

# Fix data types
df["Age"] = df["Age"].astype(int)
df["Quantity"] = df["Quantity"].astype(int)
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Save cleaned dataset
os.makedirs("output", exist_ok=True)

df.to_csv("output/cleaned_customer_sales.csv", index=False)

print("\nCleaned Dataset:")
print(df)

print("\nData Cleaning Completed Successfully!")