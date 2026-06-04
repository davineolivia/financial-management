import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Recommendation Center",
    page_icon="💡",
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

st.title("💡 Financial Recommendation Center")

st.info(f"Melihat rekomendasi untuk: {selected_customer}")

st.subheader("👤 Your Financial Snapshot")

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

st.divider()

st.subheader("💡 Personalized Recommendation")

st.success(customer_data["Recommendation"])

st.divider()

st.subheader("📊 Community Recommendation Patterns")

recommendation_count = (
    customer_df['Recommendation']
    .value_counts()
    .reset_index()
)

recommendation_count.columns = ['Recommendation', 'Count']

fig = px.bar(
    recommendation_count,
    x='Count',
    y='Recommendation',
    orientation='h'
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Health Grade Distribution")

grade_summary = (
    customer_df['Health_Grade']
    .value_counts()
    .reset_index()
)

grade_summary.columns = ['Health_Grade', 'Count']

fig_grade = px.pie(
    grade_summary,
    values='Count',
    names='Health_Grade',
    hole=0.4
)

st.plotly_chart(fig_grade, use_container_width=True)

score = customer_data["Financial_Health_Score"]

if score >= 80:
    priority = "🟢 Low Priority"
elif score >= 60:
    priority = "🟡 Medium Priority"
else:
    priority = "🔴 High Priority"

st.metric("Priority Level", priority)

if customer_data["Wants_Ratio"] > 50:
    reason = "Pengeluaran diskresioner tinggi terdeteksi (Wants > 50%)"
else:
    reason = "Perilaku pengeluaran berada dalam kisaran yang sehat"

st.info(reason)

st.subheader("📌 Action Plan")

st.write("1. Kurangi pengeluaran diskresioner sebesar 10–15%")
st.write("2. Pantau tren pengeluaran bulanan")
st.write("3. Prioritaskan Needs daripada Wants")

simulated_score = customer_data["Financial_Health_Score"] - 5

st.warning(
    f"Jika perilaku pengeluaran memburuk, skor dapat turun menjadi ~{simulated_score:.1f}"
)