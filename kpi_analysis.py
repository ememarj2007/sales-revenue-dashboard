
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_sales_data.csv")

# Convert date column
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# 1. Total Revenue
total_revenue = df["Revenue"].sum()

# 2. Total Profit
total_profit = df["Profit"].sum()

# 3. Total Orders
total_orders = df["Order_ID"].nunique()

# 4. Total Quantity Sold
total_quantity = df["Quantity"].sum()

# 5. Average Order Value
average_order_value = total_revenue / total_orders

# 6. Profit Margin
profit_margin = (total_profit / total_revenue) * 100

# 7. Best Selling Product
product_sales = df.groupby("Product")["Quantity"].sum()

best_product = product_sales.idxmax()
best_quantity = product_sales.max()

# Display KPI results
print("\n========== SALES DASHBOARD KPIs ==========")

print(f"Total Revenue       : Rs. {total_revenue:,.2f}")
print(f"Total Profit        : Rs. {total_profit:,.2f}")
print(f"Total Orders        : {total_orders}")
print(f"Total Quantity Sold : {total_quantity}")
print(f"Average Order Value : Rs. {average_order_value:,.2f}")
print(f"Profit Margin       : {profit_margin:.2f}%")

print("\n========== BEST SELLING PRODUCT ==========")

print(f"Product  : {best_product}")
print(f"Quantity : {best_quantity}")

print("\n==========================================")
