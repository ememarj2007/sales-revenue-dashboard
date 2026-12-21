
import pandas as pd

# Load original dataset
df = pd.read_csv("data/sales_data.csv")

print("Original dataset shape:", df.shape)

# 1. Convert Order_Date into datetime format
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

# 2. Remove duplicate orders
df = df.drop_duplicates(subset=["Order_ID"])

# 3. Remove records with missing important information
df = df.dropna(
    subset=["Order_ID", "Order_Date", "Product", "Revenue"]
)

# 4. Convert numerical columns into numeric format
numeric_columns = [
    "Quantity",
    "Unit_Price",
    "Discount",
    "Revenue",
    "Cost",
    "Profit"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

# 5. Remove records with invalid numerical values
df = df.dropna(subset=numeric_columns)

# 6. Remove invalid negative values
df = df[
    (df["Quantity"] > 0) &
    (df["Unit_Price"] >= 0) &
    (df["Discount"].between(0, 1)) &
    (df["Revenue"] >= 0) &
    (df["Cost"] >= 0)
]

# 7. Recalculate revenue and profit
df["Revenue"] = (
    df["Quantity"] *
    df["Unit_Price"] *
    (1 - df["Discount"])
)

df["Profit"] = df["Revenue"] - df["Cost"]

# 8. Reset index
df = df.reset_index(drop=True)

# 9. Save cleaned dataset
df.to_csv("data/cleaned_sales_data.csv", index=False)

# Display results
print("\nDATA CLEANING COMPLETED")

print("Cleaned dataset shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate Order IDs:")
print(df["Order_ID"].duplicated().sum())

print("\nCleaned dataset saved successfully!")
