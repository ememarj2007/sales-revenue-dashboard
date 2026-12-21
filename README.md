# Sales & Revenue Analytics Dashboard

An interactive data analytics dashboard built using Python, Streamlit, Pandas, and Plotly to analyze sales performance and generate meaningful business insights.

## Project Overview

The Sales & Revenue Analytics Dashboard helps users understand business performance through interactive visualizations, key performance indicators (KPIs), and data-driven insights.

Users can upload sales datasets, apply filters, analyze trends, and download filtered data.

## Features

- Upload CSV and Excel files.
- Data cleaning and validation.
- Interactive filters for date, product, category, and region.
- Six key performance indicators:
  - Total Revenue
  - Total Profit
  - Total Orders
  - Quantity Sold
  - Average Order Value
  - Profit Margin
- Interactive visualizations:
  - Monthly Revenue Trend
  - Product Sales Analysis
  - Category Revenue Distribution
  - Regional Revenue Analysis
- Business insights and recommendations.
- Filtered sales data display.
- Download filtered data as CSV.

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- OpenPyXL

## Project Structure

```text
sales-revenue-dashboard/
├── app.py
├── data_analysis.py
├── clean_data.py
├── create_dataset.py
├── kpi_analysis.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── sales_data.csv
└── screenshots/
    └── dashboard.png
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ememarj2007/sales-revenue-dashboard.git
```

### 2. Navigate to the project folder

```bash
cd sales-revenue-dashboard
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## Dataset

The project uses sample sales data containing information such as order date, customer, product, category, region, quantity, unit price, discount, revenue, cost, and profit.

Users can also upload their own CSV or Excel sales datasets with the required columns.

## Project Objective

The objective is to transform raw sales data into meaningful business insights through data cleaning, KPI analysis, interactive charts, and business recommendations.

## Future Enhancements

- Database integration.
- Sales forecasting using machine learning.
- Customer segmentation.
- Automated business reports.

## Author

Developed as a Data Analytics and Visualization project using Python.