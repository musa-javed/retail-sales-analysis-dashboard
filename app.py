
import streamlit as st
import pandas as pd
import plotly.express as px

# Page settings
st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="🛍️",
    layout="wide"
)

# Dashboard title
st.title("🛍️ Retail Sales Analysis Dashboard")
st.write("Explore retail sales, products and customer trends.")

# Load dataset
df = pd.read_csv("retail_sales_clean.csv")

# Convert date column
df["Transaction Date"] = pd.to_datetime(
    df["Transaction Date"]
)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

categories = ["All"] + sorted(
    df["Category"].dropna().unique().tolist()
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)

if selected_category != "All":
    df = df[df["Category"] == selected_category]

# Calculate KPIs
total_revenue = df["Total Spent"].sum()
total_orders = df["Transaction ID"].nunique()
total_quantity = df["Quantity"].sum()
average_order = (
    total_revenue / total_orders if total_orders else 0
)

# Display KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Products Sold", f"{total_quantity:,}")
col4.metric("Average Order Value", f"${average_order:,.2f}")

st.divider()

# Monthly sales
st.subheader("Monthly Sales Trend")

monthly_sales = (
    df.groupby(df["Transaction Date"].dt.to_period("M"))["Total Spent"]
    .sum()
    .reset_index()
)

monthly_sales["Month"] = (
    monthly_sales["Transaction Date"].astype(str)
)

fig1 = px.line(
    monthly_sales,
    x="Month",
    y="Total Spent",
    markers=True,
    title="Monthly Revenue"
)

st.plotly_chart(fig1, use_container_width=True)

# Category sales
st.subheader("Sales by Product Category")

category_sales = (
    df.groupby("Category")["Total Spent"]
    .sum()
    .reset_index()
    .sort_values("Total Spent", ascending=False)
)

fig2 = px.bar(
    category_sales,
    x="Category",
    y="Total Spent",
    title="Revenue by Category",
    color="Category"
)

st.plotly_chart(fig2, use_container_width=True)

# Payment analysis
st.subheader("Sales by Payment Method")

payment_sales = (
    df.groupby("Payment Method")["Total Spent"]
    .sum()
    .reset_index()
)

fig3 = px.pie(
    payment_sales,
    names="Payment Method",
    values="Total Spent",
    title="Payment Method Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

# Top products
st.subheader("Top 10 Best-Selling Products")

top_products = (
    df.groupby("Item")["Quantity"]
    .sum()
    .nlargest(10)
    .reset_index()
)

fig4 = px.bar(
    top_products,
    x="Quantity",
    y="Item",
    orientation="h",
    title="Top 10 Products",
    color="Quantity"
)

st.plotly_chart(fig4, use_container_width=True)

# Location analysis
st.subheader("Sales by Location")

location_sales = (
    df.groupby("Location")["Total Spent"]
    .sum()
    .reset_index()
    .sort_values("Total Spent", ascending=False)
)

fig5 = px.bar(
    location_sales,
    x="Location",
    y="Total Spent",
    title="Revenue by Location"
)

st.plotly_chart(fig5, use_container_width=True)

# Data table
st.subheader("Sales Data")

st.dataframe(df, use_container_width=True)

st.success("Dashboard loaded successfully!")
