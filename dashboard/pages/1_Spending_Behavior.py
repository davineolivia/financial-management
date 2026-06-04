import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Spending Behavior",
    page_icon="🛒",
    layout="wide"
)

# ==========================================
# LOAD DATA
# ==========================================

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

customer_df = pd.read_csv(
    BASE_DIR / "data" / "dashboard_customer.csv"
)

transaction_df = pd.read_csv(
    BASE_DIR / "data" / "dashboard_transaction.csv"
)

selected_customer = st.sidebar.selectbox(
    "👤 Select Customer",
    customer_df["Customer ID"].unique()
)

customer_data = customer_df[
    customer_df["Customer ID"] == selected_customer
].iloc[0]

customer_transactions = transaction_df[
    transaction_df["Customer ID"] == selected_customer
]

# ==========================================
# TITLE
# ==========================================

st.title("🛒 Spending Behavior Analysis")

st.info(f"Melihat data untuk: {selected_customer}")

st.markdown(
    """
    Menganalisis pola pengeluaran pelanggan, komposisi kebutuhan vs keinginan, dan preferensi kategori.
    """
)

st.divider()

# ==========================================
# NEEDS VS WANTS
# ==========================================

st.subheader("Needs vs Wants Composition")

# ==========================================
# DATA
# ==========================================

compare_df = pd.DataFrame({
    "Type": ["Needs", "Wants"],
    "Percentage": [
        customer_data["Needs_Ratio"],
        customer_data["Wants_Ratio"]
    ]
})

# ==========================================
# LAYOUT SIDE BY SIDE
# ==========================================

col1, col2 = st.columns(2)

# ==========================================
# METRICS (LEFT)
# ==========================================

with col1:
    st.metric(
        "Needs Ratio",
        f"{customer_data['Needs_Ratio']:.1f}%"
    )

    st.metric(
        "Wants Ratio",
        f"{customer_data['Wants_Ratio']:.1f}%"
    )

# ==========================================
# BAR CHART (RIGHT)
# ==========================================

with col2:
    fig = px.bar(
        compare_df,
        x="Type",
        y="Percentage",
        text="Percentage",
        color="Type"
    )

    fig.update_traces(
        texttemplate='%{text:.1f}%',
        textposition='outside'
    )

    fig.update_layout(
        yaxis_title="Percentage",
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ==========================================
# TOP CATEGORY
# ==========================================
st.subheader("Top Category (Customer Profile)")

st.info(f"Kategori pengeluaran teratas untuk pelanggan ini: {customer_data['Top_Category']}")

category_spending = (
    customer_transactions
    .groupby("Category")["Total_Spent_IDR"]
    .sum()
    .reset_index()
    .sort_values("Total_Spent_IDR", ascending=False)
)

st.subheader("📊 Spending by Category")

fig_category = px.bar(
    category_spending,
    x="Total_Spent_IDR",
    y="Category",
    orientation="h",
    text="Total_Spent_IDR"
)

fig_category.update_traces(
    texttemplate='%{text:,.0f}',
    textposition='outside'
)

st.plotly_chart(fig_category, use_container_width=True)

st.divider()