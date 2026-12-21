
import pandas as pd

df = pd.read_csv("data/sales_data.csv")

df.to_excel(
    "data/sales_data.xlsx",
    index=False
)

print("Excel file created successfully!")
