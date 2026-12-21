
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Sales & Revenue Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------
# MODERN DASHBOARD STYLING
# ---------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F4F7FB;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Dashboard title */
h1 {
    color: #172B4D;
    font-weight: 800;
}

/* Section headings */
h2, h3 {
    color: #243B64;
    font-weight: 700;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #64748B;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #173B70;
    font-weight: 700;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #172B4D;
}

/* Sidebar text */

/* Sidebar headings and labels */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {
    color: #FFFFFF !important;
}

/* Text input fields */
[data-testid="stSidebar"] input {
    color: #172B4D !important;
    background-color: #FFFFFF !important;
}

/* Date picker */
[data-testid="stSidebar"] [data-testid="stDateInput"] input {
    color: #172B4D !important;
}

/* File uploader */
[data-testid="stSidebar"] [data-testid="stFileUploader"] section {
    background-color: #FFFFFF !important;
    border-radius: 10px;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] section * {
    color: #172B4D !important;
}

/* Information message */
[data-testid="stSidebar"] [data-testid="stAlert"] * {
    color: #172B4D !important;
}

/* Multiselect text */
[data-testid="stSidebar"] [data-baseweb="select"] {
    color: #172B4D !important;
}


/* Divider */
hr {
    border-color: #DCE4EF;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------
# 2. LOAD DATASET
# ---------------------------------


# ---------------------------------
# LOAD DATASET - CSV / EXCEL
# ---------------------------------


st.sidebar.header("Data Source")

uploaded_file = st.sidebar.file_uploader(
    "Upload your sales dataset",
    type=["csv", "xlsx", "xls"]
)

if uploaded_file is not None:

    try:
        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.sidebar.success("File uploaded successfully!")

    except Exception as e:
        st.error(f"Unable to read file: {e}")
        st.stop()

else:

    df = pd.read_csv("data/cleaned_sales_data.csv")

    st.sidebar.info("Using sample sales dataset")


# Required columns
required_columns = [
    "Order_ID",
    "Order_Date",
    "Customer",
    "Product",
    "Category",
    "Region",
    "Quantity",
    "Unit_Price",
    "Discount",
    "Revenue",
    "Cost",
    "Profit"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(
        "Missing required columns: "
        + ", ".join(missing_columns)
    )
    st.stop()

# Convert date column
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

# Remove invalid date records
df = df.dropna(subset=["Order_Date"])
if df.empty:
    st.error("The dataset contains no valid sales records.")
    st.stop()
# Display uploaded data information
st.sidebar.write("Total records:", len(df))

# ---------------------------------
# 3. DASHBOARD TITLE
# ---------------------------------


# Professional Dashboard Header

st.markdown("""
<div style="
    background: linear-gradient(120deg, #172B4D, #2563EB);
    padding: 30px;
    border-radius: 15px;
    margin-bottom: 25px;
">
    <h1 style="color: white; margin-bottom: 8px;">
        Sales & Revenue Analytics
    </h1>
    <p style="color: #DBEAFE; font-size: 16px; margin: 0;">
        Monitor business performance, analyze sales trends,
        and discover actionable business insights.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------
# 4. SIDEBAR FILTERS
# ---------------------------------

st.sidebar.header("Dashboard Filters")

# Date filter
min_date = df["Order_Date"].min().date()
max_date = df["Order_Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Product filter
products = sorted(df["Product"].unique())

selected_products = st.sidebar.multiselect(
    "Select Products",
    products,
    default=products
)

# Category filter
categories = sorted(df["Category"].unique())

selected_categories = st.sidebar.multiselect(
    "Select Categories",
    categories,
    default=categories
)

# Region filter
regions = sorted(df["Region"].unique())

selected_regions = st.sidebar.multiselect(
    "Select Regions",
    regions,
    default=regions
)

# ---------------------------------
# 5. APPLY FILTERS
# ---------------------------------

filtered_df = df.copy()

if len(date_range) == 2:

    start_date = pd.Timestamp(date_range[0])

    end_date = pd.Timestamp(date_range[1]) + pd.Timedelta(days=1)

    filtered_df = filtered_df[
        (filtered_df["Order_Date"] >= start_date) &
        (filtered_df["Order_Date"] < end_date)
    ]

filtered_df = filtered_df[
    (filtered_df["Product"].isin(selected_products)) &
    (filtered_df["Category"].isin(selected_categories)) &
    (filtered_df["Region"].isin(selected_regions))
]

st.divider()

# ---------------------------------
# 6. DISPLAY FILTERED KPIs
# ---------------------------------

st.subheader("Business Performance")

if filtered_df.empty:

    st.warning("No sales records found for the selected filters.")

else:

    total_revenue = filtered_df["Revenue"].sum()

    total_profit = filtered_df["Profit"].sum()

    total_orders = filtered_df["Order_ID"].nunique()

    total_quantity = filtered_df["Quantity"].sum()

    average_order_value = total_revenue / total_orders

    profit_margin = (
        total_profit / total_revenue * 100
        if total_revenue != 0 else 0
    )

    
# Modern KPI Layout


    kpi1, kpi2, kpi3 = st.columns(3)

    with kpi1:
        st.metric(
            "Total Revenue",
            f"₹{total_revenue:,.0f}"
        )

    with kpi2:
        st.metric(
            "Total Profit",
            f"₹{total_profit:,.0f}"
        )

    with kpi3:
        st.metric(
            "Total Orders",
            f"{total_orders:,}"
        )

    kpi4, kpi5, kpi6 = st.columns(3)

    with kpi4:
        st.metric(
            "Quantity Sold",
            f"{total_quantity:,}"
        )

    with kpi5:
        st.metric(
            "Average Order Value",
            f"₹{average_order_value:,.2f}"
        )

    with kpi6:
        st.metric(
            "Profit Margin",
            f"{profit_margin:.2f}%"
        )


    st.divider()

    # ---------------------------------
    # 7. MONTHLY REVENUE TREND
    # ---------------------------------

    st.subheader("Monthly Revenue Trend")

    monthly_revenue = (
        filtered_df.groupby(
            filtered_df["Order_Date"].dt.to_period("M")
        )["Revenue"].sum().reset_index()
    )

    monthly_revenue["Month"] = (
        monthly_revenue["Order_Date"].astype(str)
    )

    
    fig1 = px.line(
        monthly_revenue,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend",
        template="plotly_white",
        color_discrete_sequence=["#2563EB"]
    )

    fig1.update_traces(
        line=dict(width=3),
        marker=dict(size=9)
    )

    fig1.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        title_font_size=18,
        title_font_color="#172B4D",
        xaxis_title="Month",
        yaxis_title="Revenue (₹)",
        margin=dict(l=20, r=20, t=60, b=20)
    )


    #st.plotly_chart(fig1, use_container_width=True)

    # ---------------------------------
    # 8. PRODUCT-WISE SALES
    # ---------------------------------

    st.subheader("Top Performing Products")

    product_sales = (
        filtered_df.groupby("Product")["Quantity"]
        .sum()
        .reset_index()
        .sort_values("Quantity", ascending=False)
    )

    
    fig2 = px.bar(
        product_sales,
        x="Product",
        y="Quantity",
        title="Product-wise Sales Performance",
        template="plotly_white",
        color="Quantity",
        color_continuous_scale="Blues",
        text="Quantity"
    )

    fig2.update_traces(
        textposition="outside",
        marker_line_width=0
    )

    fig2.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        title_font_size=18,
        title_font_color="#172B4D",
        xaxis_title="Product",
        yaxis_title="Quantity Sold",
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=60, b=20)
    )


    #st.plotly_chart(fig2, use_container_width=True)

    # ---------------------------------
    # 9. CATEGORY-WISE REVENUE
    # ---------------------------------

    st.subheader("Category-wise Revenue")

    category_revenue = (
        filtered_df.groupby("Category")["Revenue"]
        .sum()
        .reset_index()
    )

    

    fig3 = px.pie(
        category_revenue,
        names="Category",
        values="Revenue",
        title="Revenue Contribution by Category",
        hole=0.55,
        template="plotly_white",
        color_discrete_sequence=[
            "#2563EB",
            "#0F766E",
            "#F59E0B",
            "#8B5CF6"
        ]
    )

    fig3.update_traces(
        textposition="inside",
        textinfo="percent+label",
        marker=dict(line=dict(color="white", width=3))
    )

    fig3.update_layout(
        paper_bgcolor="white",
        title_font_size=18,
        title_font_color="#172B4D",
        legend_title_text="Category",
        margin=dict(l=20, r=20, t=60, b=20)
    )


    #st.plotly_chart(fig3, use_container_width=True)

    # ---------------------------------
    # 10. REGION-WISE REVENUE
    # ---------------------------------

    st.subheader("Region-wise Revenue")

    region_revenue = (
        filtered_df.groupby("Region")["Revenue"]
        .sum()
        .reset_index()
    )

    
    fig4 = px.bar(
        region_revenue,
        x="Region",
        y="Revenue",
        title="Revenue Performance by Region",
        template="plotly_white",
        color="Revenue",
        color_continuous_scale="Teal",
        text_auto=",.0f"
    )

    fig4.update_traces(
        textposition="outside",
        marker_line_width=0
    )

    fig4.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        title_font_size=18,
        title_font_color="#172B4D",
        xaxis_title="Region",
        yaxis_title="Revenue (₹)",
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=60, b=20)
    )


    #st.plotly_chart(fig4, use_container_width=True)
    # Modern two-column chart layout

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.plotly_chart(fig1, use_container_width=True)

    with chart_col2:
        st.plotly_chart(fig2, use_container_width=True)

    chart_col3, chart_col4 = st.columns(2)

    with chart_col3:
        st.plotly_chart(fig3, use_container_width=True)

    with chart_col4:
        st.plotly_chart(fig4, use_container_width=True)
    # ---------------------------------
    # 11. ADVANCED BUSINESS INSIGHTS
    # ---------------------------------

    st.divider()

    st.subheader("Advanced Business Insights")

    # Highest revenue month
    filtered_df["Month"] = (
        filtered_df["Order_Date"].dt.to_period("M").astype(str)
    )

    monthly_data = (
        filtered_df.groupby("Month")["Revenue"]
        .sum()
    )

    best_month = monthly_data.idxmax()
    best_month_revenue = monthly_data.max()

    # Most profitable product
    product_profit = (
        filtered_df.groupby("Product")["Profit"]
        .sum()
    )

    best_profit_product = product_profit.idxmax()
    best_profit = product_profit.max()

    # Best performing region
    region_data = (
        filtered_df.groupby("Region")["Revenue"]
        .sum()
    )

    best_region = region_data.idxmax()
    best_region_revenue = region_data.max()

    # Highest revenue category
    category_data = (
        filtered_df.groupby("Category")["Revenue"]
        .sum()
    )

    best_category = category_data.idxmax()
    best_category_revenue = category_data.max()

    # Display insights
    insight1, insight2 = st.columns(2)

    with insight1:
        st.metric(
            "Highest Revenue Month",
            best_month,
            f"₹{best_month_revenue:,.0f}"
        )

        st.metric(
            "Most Profitable Product",
            best_profit_product,
            f"₹{best_profit:,.0f} profit"
        )

    with insight2:
        st.metric(
            "Best Performing Region",
            best_region,
            f"₹{best_region_revenue:,.0f}"
        )

        st.metric(
            "Top Revenue Category",
            best_category,
            f"₹{best_category_revenue:,.0f}"
        )

    # ---------------------------------
    # 12. BUSINESS RECOMMENDATIONS
    # ---------------------------------

    
    st.subheader("Business Recommendations")

    rec1, rec2, rec3 = st.columns(3)

    with rec1:
        st.markdown(f"""
        <div style="
            background-color: white;
            padding: 20px;
            border-radius: 12px;
            border-top: 5px solid #2563EB;
            min-height: 190px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        ">
            <h4 style="color: #2563EB;">Top Product</h4>
            <h3 style="color: #172B4D;">{best_profit_product}</h3>
            <p style="color: #64748B;">
                Focus on this product because it generates
                the highest total profit.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with rec2:
        st.markdown(f"""
        <div style="
            background-color: white;
            padding: 20px;
            border-radius: 12px;
            border-top: 5px solid #0F766E;
            min-height: 190px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        ">
            <h4 style="color: #0F766E;">Best Region</h4>
            <h3 style="color: #172B4D;">{best_region}</h3>
            <p style="color: #64748B;">
                Explore opportunities to expand sales
                in this high-performing region.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with rec3:
        st.markdown(f"""
        <div style="
            background-color: white;
            padding: 20px;
            border-radius: 12px;
            border-top: 5px solid #F59E0B;
            min-height: 190px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        ">
            <h4 style="color: #D97706;">Top Category</h4>
            <h3 style="color: #172B4D;">{best_category}</h3>
            <p style="color: #64748B;">
                Maintain sufficient stock for products
                in this high-revenue category.
            </p>
        </div>
        """, unsafe_allow_html=True)


    # ---------------------------------
    # 11. FILTERED SALES DATA
    # ---------------------------------

    st.divider()

    st.subheader("Filtered Sales Data")

    st.write(
        f"Showing {len(filtered_df)} records"
    )

    
    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True,
        height=400
    )


    # ---------------------------------
    # 12. DOWNLOAD FILTERED DATA
    # ---------------------------------

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Sales Data",
        data=csv,
        file_name="filtered_sales_data.csv",
        mime="text/csv"
    )


# ---------------------------------
# PROFESSIONAL DASHBOARD FOOTER
# ---------------------------------

st.divider()

st.markdown("""
<div style="
    text-align: center;
    padding: 20px;
    background-color: #172B4D;
    border-radius: 12px;
">
    <h4 style="color: white; margin-bottom: 8px;">
        Sales & Revenue Analytics Dashboard
    </h4>
    <p style="color: #CBD5E1; margin: 0;">
        Built with Python, Pandas, Streamlit and Plotly
    </p>
    <p style="color: #94A3B8; font-size: 12px;">
        Data-driven insights for better business decisions
    </p>
</div>
""", unsafe_allow_html=True)

st.caption("Dashboard Status: Successfully Loaded")

