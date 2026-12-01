
import pandas as pd
import os

# --------------------------------
# 1. Load Dataset
# --------------------------------

print("EXPLORATORY DATA ANALYSIS")
print("=" * 40)

df = pd.read_csv("data/customer_sales.csv")

print("\nDataset Loaded Successfully!")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# --------------------------------
# 2. Dataset Overview
# --------------------------------

print("\n1. FIRST FIVE RECORDS")
print(df.head())

print("\n2. DATASET INFORMATION")
df.info()

print("\n3. STATISTICAL SUMMARY")
print(df.describe())

# --------------------------------
# 3. Check Missing Values
# --------------------------------

print("\n4. MISSING VALUES")
print(df.isnull().sum())

# --------------------------------
# 4. Check Duplicate Records
# --------------------------------

print("\n5. DUPLICATE RECORDS")
print(df.duplicated().sum())

# --------------------------------
# 5. Calculate Total Sales
# --------------------------------

df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

print("\n6. TOTAL SALES")
print(df["Total_Sales"].sum())

print("\n7. AVERAGE SALES")
print(round(df["Total_Sales"].mean(), 2))

# --------------------------------
# 6. Category-wise Sales
# --------------------------------

category_sales = df.groupby("Category")["Total_Sales"].sum()

print("\n8. CATEGORY-WISE SALES")
print(category_sales)

# --------------------------------
# 7. Region-wise Sales
# --------------------------------

region_sales = df.groupby("Region")["Total_Sales"].sum()

print("\n9. REGION-WISE SALES")
print(region_sales)

# --------------------------------
# 8. Product-wise Sales
# --------------------------------

product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\n10. PRODUCT-WISE SALES")
print(product_sales)

# --------------------------------
# 9. Payment Mode Analysis
# --------------------------------

payment_analysis = df["Payment_Mode"].value_counts()

print("\n11. PAYMENT MODE ANALYSIS")
print(payment_analysis)

# --------------------------------
# 10. Best Selling Product
# --------------------------------

best_product = df.groupby("Product")["Quantity"].sum().idxmax()

print("\n12. BEST SELLING PRODUCT")
print(best_product)

# --------------------------------
# 11. Highest Sales Region
# --------------------------------

best_region = region_sales.idxmax()

print("\n13. HIGHEST SALES REGION")
print(best_region)

# --------------------------------
# 12. Monthly Sales Analysis
# --------------------------------

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

df["Month"] = df["Order_Date"].dt.month_name()

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("\n14. MONTHLY SALES")
print(monthly_sales)

# --------------------------------
# 13. Save Analysis Output
# --------------------------------

os.makedirs("output", exist_ok=True)

df.to_csv("output/eda_sales_analysis.csv", index=False)

category_sales.to_csv("output/category_sales.csv")
region_sales.to_csv("output/region_sales.csv")
product_sales.to_csv("output/product_sales.csv")
monthly_sales.to_csv("output/monthly_sales.csv")

print("\n" + "=" * 40)
print("EDA COMPLETED SUCCESSFULLY!")
print("All output files saved in output folder.")
print("=" * 40)
