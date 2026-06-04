import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Financial Health",
    page_icon="📊",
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

selected_customer = st.sidebar.selectbox(
    "👤 Select Customer",
    customer_df["Customer ID"].unique()
)

customer_data = customer_df[
    customer_df["Customer ID"] == selected_customer
].iloc[0]

# ==========================================
# TITLE
# ==========================================

st.title("📊 Financial Health Analysis")

st.info(f"Melihat data untuk: {selected_customer}")

st.subheader("👤 Customer Health Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Health Score",
        f"{customer_data['Financial_Health_Score']:.1f}"
    )

with col2:
    st.metric(
        "Health Grade",
        customer_data['Health_Grade']
    )

with col3:
    st.metric(
        "Needs Ratio",
        f"{customer_data['Needs_Ratio']:.1f}%"
    )

st.subheader("💡 Personalized Insight")

st.success(customer_data['Recommendation'])

st.divider()

col1, col2 = st.columns(2)

with col1:

    st.subheader("🏆 Top 10 Customers")

    top10 = customer_df.nlargest(
        10,
        'Financial_Health_Score'
    )

    st.dataframe(
        top10[
            [
                'Customer ID',
                'Financial_Health_Score',
                'Health_Grade'
            ]
        ],
        use_container_width=True
    )

with col2:

    st.subheader("⚠️ Bottom 10 Customers")

    bottom10 = customer_df.nsmallest(
        10,
        'Financial_Health_Score'
    )

    st.dataframe(
        bottom10[
            [
                'Customer ID',
                'Financial_Health_Score',
                'Health_Grade'
            ]
        ],
        use_container_width=True
    )

st.divider()

st.subheader("Health Score Distribution")

fig_score = px.histogram(
    customer_df,
    x='Financial_Health_Score',
    nbins=20
)

st.plotly_chart(fig_score, use_container_width=True)

fig = px.bar(
    x=["Score"],
    y=[customer_data["Financial_Health_Score"]],
    text=[customer_data["Financial_Health_Score"]]
)

fig = px.bar(
    x=["Score"],
    y=[customer_data["Financial_Health_Score"]],
    text=[customer_data["Financial_Health_Score"]]
)

score = customer_data["Financial_Health_Score"]

if score >= 80:
    st.success("Kesehatan Keuangan Sangat Baik")
elif score >= 60:
    st.warning("Kesehatan Keuangan Sedang")
else:
    st.error("Risiko Keuangan Tinggi")

percentile = (customer_df["Financial_Health_Score"] < score).mean() * 100

st.info(f"Anda lebih baik daripada {percentile:.0f}% pelanggan")