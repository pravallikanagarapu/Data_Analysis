# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("sample_data.csv")

# Show first 5 rows
print("First 5 rows:")
print(df.head())

# Basic info
print("\nDataset Info:")
print(df.info())

# Total sales
total_sales = df["Sales"].sum()
print("\nTotal Sales:", total_sales)

# Sales by Product
sales_by_product = df.groupby("Product")["Sales"].sum()
print("\nSales by Product:")
print(sales_by_product)

# Sales by Region
sales_by_region = df.groupby("Region")["Sales"].sum()
print("\nSales by Region:")
print(sales_by_region)

# Plot: Sales by Product
sales_by_product.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

# Plot: Sales by Region
sales_by_region.plot(kind="pie", autopct='%1.1f%%')
plt.title("Sales Distribution by Region")
plt.show()
