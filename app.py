import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Sale Visualization", layout="wide")
sns.set_style("whitegrid")

st.title("📊 Sale Visualization Dashboard")
st.markdown("Based on `sales_data_sample.csv` — visualize sales by time, product line, territory, country, and deal size.")

@st.cache_data
def load_data():
    df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
    df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], errors="coerce")
    df["YEAR"] = df["YEAR_ID"].astype(str)
    df["MONTH"] = df["ORDERDATE"].dt.to_period("M").astype(str)
    return df

df = load_data()

# -----------------------------
# KPIs
# -----------------------------
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${df['SALES'].sum():,.0f}")
col2.metric("Orders", f"{df['ORDERNUMBER'].nunique()}")
col3.metric("Avg Order Line", f"${df['SALES'].mean():,.0f}")
col4.metric("Customers", f"{df['CUSTOMERNAME'].nunique()}")

st.divider()

# -----------------------------
# Tabs
# -----------------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["📈 Monthly Trend", "🏷️ By Product Line", "🌍 By Territory", "🌎 Top Countries", "📦 Deal Size"]
)

with tab1:
    monthly = df.groupby("MONTH")["SALES"].sum().reset_index().sort_values("MONTH")
    fig, ax = plt.subplots(figsize=(12, 4))
    sns.lineplot(data=monthly, x="MONTH", y="SALES", marker="o", color="teal", ax=ax)
    ax.set_title("Monthly Sales Trend")
    ax.tick_params(axis="x", rotation=45)
    st.pyplot(fig)

with tab2:
    prod = df.groupby("PRODUCTLINE")["SALES"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(x=prod.values, y=prod.index, palette="viridis", ax=ax)
    ax.set_title("Total Sales by Product Line")
    ax.set_xlabel("Total Sales")
    ax.set_ylabel("Product Line")
    st.pyplot(fig)

with tab3:
    terr = df.groupby("TERRITORY")["SALES"].sum()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(terr.values, labels=terr.index, autopct="%1.1f%%", startangle=140)
    ax.set_title("Sales Share by Territory")
    st.pyplot(fig)

with tab4:
    top_countries = df.groupby("COUNTRY")["SALES"].sum().sort_values(ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(x=top_countries.values, y=top_countries.index, palette="mako", ax=ax)
    ax.set_title("Top 10 Countries by Sales")
    ax.set_xlabel("Total Sales")
    ax.set_ylabel("Country")
    st.pyplot(fig)

with tab5:
    deal = df.groupby("DEALSIZE")["SALES"].sum()
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x=deal.index, y=deal.values, palette="pastel", ax=ax)
    ax.set_title("Sales by Deal Size")
    ax.set_xlabel("Deal Size")
    ax.set_ylabel("Total Sales")
    st.pyplot(fig)

# -----------------------------
# Data preview
# -----------------------------
st.subheader("📋 Data Preview")
st.dataframe(df.head(50))

st.download_button(
    "⬇️ Download Processed CSV",
    df.to_csv(index=False).encode("utf-8"),
    "sales_data_processed.csv",
    "text/csv"
)
