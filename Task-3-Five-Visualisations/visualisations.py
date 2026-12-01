
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# Load dataset
df = pd.read_csv("data/customer_sales.csv")

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Convert order date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("Dataset loaded successfully!")
print(df.head())

# 1. Category-wise Sales - Bar Chart
category_sales = df.groupby("Category")["Total_Sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/1_category_sales.png")
plt.close()

# 2. Region-wise Sales - Pie Chart
region_sales = df.groupby("Region")["Total_Sales"].sum()

plt.figure(figsize=(7, 7))
region_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Region-wise Sales")
plt.ylabel("")
plt.tight_layout()
plt.savefig("output/2_region_sales.png")
plt.close()

# 3. Monthly Sales - Line Chart
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("Month")["Total_Sales"].sum()

plt.figure(figsize=(9, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("output/3_monthly_sales.png")
plt.close()

# 4. Product-wise Quantity - Bar Chart
product_quantity = df.groupby("Product")["Quantity"].sum()

plt.figure(figsize=(8, 5))
product_quantity.plot(kind="bar")
plt.title("Product-wise Quantity Sold")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("output/4_product_quantity.png")
plt.close()

# 5. Payment Mode - Pie Chart
payment_count = df["Payment_Mode"].value_counts()

plt.figure(figsize=(7, 7))
payment_count.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Mode Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("output/5_payment_mode.png")
plt.close()

print("\nAll 5 visualisations created successfully!")
print("Charts saved inside the output folder.")
