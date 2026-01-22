import pandas as pd

file_path = r"C:\Users\dharshan\Pictures\sales project trends\sales_cleaned.xlsx"

df = pd.read_excel(file_path)

print(df.head())
# Dataset information
print(df.info())

# Summary statistics
print(df.describe())
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
sales_by_region = df.groupby("Region")["Sales"].sum()
print(sales_by_region)
sales_by_category = df.groupby("Category")["Sales"].sum()
print(sales_by_category)
# Convert OrderDate to datetime
df["OrderDate"] = pd.to_datetime(df["OrderDate"])

# Monthly sales trend
monthly_sales = df.groupby(df["OrderDate"].dt.month)["Sales"].sum()
print(monthly_sales)
import matplotlib.pyplot as plt

monthly_sales.plot(kind="line")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
