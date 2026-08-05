import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")
df = pd.read_csv("retail_sales_cleaned.csv", parse_dates=["OrderDate"])

st.title("📊 Retail Sales Analysis Dashboard")
st.markdown("Interactive dashboard exploring sales trends, top products, and regional performance.")

st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Select Region(s)", options=df["Region"].unique(), default=df["Region"].unique())
categories = st.sidebar.multiselect("Select Category(s)", options=df["Category"].unique(), default=df["Category"].unique())
date_range = st.sidebar.date_input("Order Date Range", value=(df["OrderDate"].min(), df["OrderDate"].max()))

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories)) &
    (df["OrderDate"] >= pd.to_datetime(date_range[0])) &
    (df["OrderDate"] <= pd.to_datetime(date_range[1]))
]

col1, col2, col3 = st.columns(3)
total_revenue = filtered_df["TotalSales"].sum()
total_orders = filtered_df["OrderID"].nunique()
avg_order_value = filtered_df["TotalSales"].mean() if total_orders > 0 else 0
col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Avg Order Value", f"₹{avg_order_value:,.0f}")

st.subheader("Monthly Sales Trend")
monthly = filtered_df.groupby(filtered_df["OrderDate"].dt.to_period("M"))["TotalSales"].sum().reset_index()
monthly["OrderDate"] = monthly["OrderDate"].astype(str)
fig_trend = px.line(monthly, x="OrderDate", y="TotalSales", markers=True)
st.plotly_chart(fig_trend, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    st.subheader("Sales by Category")
    cat_sales = filtered_df.groupby("Category")["TotalSales"].sum().sort_values(ascending=False).reset_index()
    fig_cat = px.bar(cat_sales, x="TotalSales", y="Category", orientation="h", color="Category")
    st.plotly_chart(fig_cat, use_container_width=True)
with col2:
    st.subheader("Sales by Region")
    region_sales = filtered_df.groupby("Region")["TotalSales"].sum().reset_index()
    fig_region = px.pie(region_sales, names="Region", values="TotalSales", hole=0.4)
    st.plotly_chart(fig_region, use_container_width=True)

st.subheader("Top 10 Best-Selling Products")
top_products = filtered_df.groupby("Product")["TotalSales"].sum().sort_values(ascending=False).head(10).reset_index()
fig_top = px.bar(top_products, x="TotalSales", y="Product", orientation="h", color="TotalSales", color_continuous_scale="Blues")
fig_top.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(fig_top, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    st.subheader("Payment Mode Distribution")
    payment_counts = filtered_df["PaymentMode"].value_counts().reset_index()
    payment_counts.columns = ["PaymentMode", "Count"]
    fig_pay = px.pie(payment_counts, names="PaymentMode", values="Count")
    st.plotly_chart(fig_pay, use_container_width=True)
with col2:
    st.subheader("Top 5 Cities by Sales")
    city_sales = filtered_df.groupby("City")["TotalSales"].sum().sort_values(ascending=False).head(5).reset_index()
    fig_city = px.bar(city_sales, x="City", y="TotalSales", color="City")
    st.plotly_chart(fig_city, use_container_width=True)

st.subheader("Explore Raw Data")
st.dataframe(filtered_df, use_container_width=True)