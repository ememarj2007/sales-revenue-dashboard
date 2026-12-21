
import pandas as pd

# Load the sales dataset
df = pd.read_csv("data/sales_data.csv")

# 1. Display first 5 records
print("\nFIRST 5 RECORDS")
print(df.head())

# 2. Display last 5 records
print("\nLAST 5 RECORDS")
print(df.tail())

# 3. Display dataset shape
print("\nDATASET SHAPE")
print(df.shape)

# 4. Display column names
print("\nCOLUMN NAMES")
print(df.columns)

# 5. Display data types
print("\nDATA TYPES")
print(df.dtypes)

# 6. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 7. Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 8. Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# 9. Calculate total revenue
print("\nTOTAL REVENUE")
print(df["Revenue"].sum())

# 10. Calculate total profit
print("\nTOTAL PROFIT")
print(df["Profit"].sum())

# 11. Calculate total quantity sold
print("\nTOTAL QUANTITY SOLD")
print(df["Quantity"].sum())

# 12. Find top-selling products
print("\nTOP SELLING PRODUCTS")
print(df.groupby("Product")["Quantity"].sum().sort_values(ascending=False))

# 13. Revenue by category
print("\nREVENUE BY CATEGORY")
print(df.groupby("Category")["Revenue"].sum().sort_values(ascending=False))
