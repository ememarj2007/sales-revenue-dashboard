
import pandas as pd
import random
from datetime import datetime, timedelta

# Make the dataset reproducible
random.seed(42)

# Sample product information
products = {
    "Laptop": ("Electronics", 50000, 35000),
    "Mobile": ("Electronics", 20000, 14000),
    "Headphones": ("Electronics", 2000, 1000),
    "Keyboard": ("Accessories", 1500, 800),
    "Mouse": ("Accessories", 800, 400),
    "Chair": ("Furniture", 5000, 3000),
    "Table": ("Furniture", 8000, 5000),
    "Notebook": ("Stationery", 100, 50),
    "Pen": ("Stationery", 20, 10),
    "Bag": ("Accessories", 1200, 600)
}

regions = ["North", "South", "East", "West"]
customers = [f"Customer_{i}" for i in range(1, 101)]

sales = []

start_date = datetime(2025, 1, 1)

# Generate 500 sales records
for i in range(1, 501):

    product = random.choice(list(products.keys()))

    category, price, cost_price = products[product]

    quantity = random.randint(1, 10)

    discount = random.choice([0, 0.05, 0.10, 0.15, 0.20])

    order_date = start_date + timedelta(
        days=random.randint(0, 364)
    )

    revenue = quantity * price * (1 - discount)

    cost = quantity * cost_price

    profit = revenue - cost

    sales.append({
        "Order_ID": f"ORD{i:04d}",
        "Order_Date": order_date.strftime("%Y-%m-%d"),
        "Customer": random.choice(customers),
        "Product": product,
        "Category": category,
        "Region": random.choice(regions),
        "Quantity": quantity,
        "Unit_Price": price,
        "Discount": discount,
        "Revenue": round(revenue, 2),
        "Cost": round(cost, 2),
        "Profit": round(profit, 2)
    })

# Convert records into a DataFrame
df = pd.DataFrame(sales)

# Save as CSV
df.to_csv("data/sales_data.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
print(df.head())
