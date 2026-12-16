from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("Sales Dashboard")

@st.cache_data
def load_data():
    data_path = Path(__file__).resolve().parent.parent / "data" / "sales.csv"
    return pd.read_csv(data_path, parse_dates=["date"])

df = load_data()
st.sidebar.header("Filter Options")
region = st.sidebar.selectbox("Select Region", ["All"] + sorted(df["region"].unique().tolist()))
if region != "All":
    df = df[df["region"] == region]
product = st.sidebar.selectbox("Select Product", ["All"] + sorted(df["product"].unique().tolist()))
if product != "All":
    df = df[df["product"] == product]

st.subheader("Summary Metrics")
col1, col2 = st.columns(2)
col1.metric("Total Units Sold", int(df["units_sold"].sum()))
col2.metric("Total Revenue", f"${df['revenue'].sum():,.2f}")

st.subheader("Revenue Over Time")
revenue_over_time = df.groupby("date")["revenue"].sum().reset_index()
if df.empty:
    st.info("No matching sales records.")
else:
    st.line_chart(revenue_over_time.set_index("date"))

st.subheader("Filtered Sales Data")
st.dataframe(df, use_container_width=True, hide_index=True)
