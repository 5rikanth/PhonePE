import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv("d:/labmentix/data.csv")

# -----------------------------
# App Title
# -----------------------------
st.set_page_config(page_title="PhonePe Dashboard", layout="wide")
st.title(" PhonePe Transaction Analysis Dashboard")

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("Filters")

year_list = sorted(df["year"].unique())
state_list = sorted(df["state"].unique())

selected_year = st.sidebar.selectbox("Select Year", year_list)
selected_state = st.sidebar.selectbox("Select State", state_list)

filtered_df = df[(df["year"] == selected_year) & (df["state"] == selected_state)]

# -----------------------------
# KPI Section
# -----------------------------
st.subheader(" Key Metrics")

col1, col2 = st.columns(2)

col1.metric("Total Transactions", int(filtered_df["count"].sum()))
col2.metric("Total Amount", f"₹ {int(filtered_df['amount'].sum()):,}")

# -----------------------------
# Chart 1: Transaction Type
# -----------------------------
st.subheader("💳 Transaction Type Distribution")

type_data = filtered_df.groupby("transaction_type")["amount"].sum()

fig1, ax1 = plt.subplots()
sns.barplot(x=type_data.index, y=type_data.values, ax=ax1)
plt.xticks(rotation=45)
ax1.set_xlabel("Transaction Type")
ax1.set_ylabel("Amount")

st.pyplot(fig1)

# -----------------------------
# Chart 2: Year-wise Trend
# -----------------------------
st.subheader(" Year-wise Transaction Trend")

year_data = df.groupby("year")["amount"].sum()

fig2, ax2 = plt.subplots()
sns.lineplot(x=year_data.index, y=year_data.values, marker='o', ax=ax2)

ax2.set_xlabel("Year")
ax2.set_ylabel("Total Amount")

st.pyplot(fig2)

# -----------------------------
# Chart 3: Top 10 States
# -----------------------------
st.subheader(" Top 10 States by Transaction Amount")

top_states = df.groupby("state")["amount"].sum().sort_values(ascending=False).head(10)

fig3, ax3 = plt.subplots()
sns.barplot(x=top_states.values, y=top_states.index, ax=ax3)

ax3.set_xlabel("Amount")
ax3.set_ylabel("State")

st.pyplot(fig3)

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("Built using Streamlit | PhonePe ML Project")