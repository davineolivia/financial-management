import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Financial Management Dashboard",
    page_icon="💰",
    layout="wide"
)

# ==================================================
# HELPER FUNCTION
# ==================================================

def format_rupiah(value):
    return f"Rp {value:,.0f}".replace(",", ".")

# ==================================================
# LOAD DATA
# ==================================================

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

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

st.sidebar.divider()

# ==========================================
# CUSTOMER DATA
# ==========================================

customer_data = customer_df[
    customer_df['Customer ID']
    == selected_customer
].iloc[0]

customer_transactions = transaction_df[
    transaction_df['Customer ID']
    == selected_customer
].copy()

customer_transactions['Transaction Date'] = pd.to_datetime(
    customer_transactions['Transaction Date']
)

# ==================================================
# TITLE
# ==================================================

st.title("💰 Financial Management Dashboard")

st.markdown(
    """
    Analisis pengeluaran keuangan dan sistem pemantauan kesehatan keuangan.
    """
)

st.divider()

# ==================================================
# KPI SECTION
# ==================================================

total_spending = customer_data[
    'Total_Spending'
]

total_transactions = customer_data[
    'Total_Transactions'
]

health_score = customer_data[
    'Financial_Health_Score'
]

needs_ratio = customer_data[
    'Needs_Ratio'
]

st.subheader(
    f"📊 Overview - {selected_customer}"
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "💰 Total Spending",
        format_rupiah(total_spending)
    )

with col2:
    st.metric(
        "🧾 Transactions",
        int(total_transactions)
    )

with col3:
    st.metric(
        "📈 Health Score",
        round(health_score,1)
    )

with col4:
    st.metric(
        "❤️ Needs Ratio",
        f"{needs_ratio:.1f}%"
    )

st.subheader("Customer Profile")

col1, col2, col3 = st.columns(3)

with col1:
    st.info(
        f"Top Category: {customer_data['Top_Category']}"
    )

with col2:
    st.info(
        f"Health Grade: {customer_data['Health_Grade']}"
    )

with col3:
    st.info(
        f"Recommendation: {customer_data['Recommendation']}"
    )

st.divider()

col1, col2 = st.columns(2)

customer_transactions['YearMonth'] = (
    customer_transactions['Transaction Date']
    .dt.to_period('M')
    .astype(str)
)

monthly_spending = (
    customer_transactions
    .groupby('YearMonth')['Total_Spent_IDR']
    .sum()
    .reset_index()
)

with col1:
    st.markdown("### 📅 Monthly Spending Trend")

    fig_monthly = px.line(
        monthly_spending,
        x='YearMonth',
        y='Total_Spent_IDR',
        markers=True
    )

    fig_monthly.update_layout(
        xaxis_title="Month",
        yaxis_title="Spending (IDR)"
    )

    st.plotly_chart(fig_monthly, use_container_width=True)

needs_wants_summary = (
    customer_transactions
    .groupby('Needs_Wants')['Total_Spent_IDR']
    .sum()
    .reset_index()
)

with col2:
    st.markdown("### 🥯 Needs vs Wants")

    fig_needs_wants = px.pie(
        needs_wants_summary,
        names='Needs_Wants',
        values='Total_Spent_IDR',
        hole=0.5
    )

    st.plotly_chart(fig_needs_wants, use_container_width=True)

# # ==================================================
# # MONTHLY TREND
# # ==================================================

# customer_transactions['YearMonth'] = (
#     customer_transactions['Transaction Date']
#     .dt.to_period('M')
#     .astype(str)
# )

# st.write(customer_transactions.head())

# monthly_spending = (
#     customer_transactions
#     .groupby('YearMonth')['Total_Spent_IDR']
#     .sum()
#     .reset_index()
# )

# st.divider()

# st.subheader(
#     "📅 Monthly Spending Trend"
# )

# fig_monthly = px.line(
#     monthly_spending,
#     x='YearMonth',
#     y='Total_Spent_IDR',
#     markers=True
# )

# fig_monthly.update_layout(
#     xaxis_title="Month",
#     yaxis_title="Spending (IDR)"
# )

# st.plotly_chart(
#     fig_monthly,
#     use_container_width=True
# )

# # ==================================================
# # Spending Needs vs Wants
# # ==================================================

# needs_wants_summary = (
#     customer_transactions
#     .groupby('Needs_Wants')['Total_Spent_IDR']
#     .sum()
#     .reset_index()
# )

# st.divider()

# st.subheader(
#     "🥯 Needs vs Wants Composition"
# )

# fig_needs_wants = px.pie(
#     needs_wants_summary,
#     names='Needs_Wants',
#     values='Total_Spent_IDR',
#     hole=0.5
# )

# st.plotly_chart(
#     fig_needs_wants,
#     use_container_width=True
# )

# needs_spending = customer_transactions[
#     customer_transactions['Needs_Wants'] == 'Needs'
# ]['Total_Spent_IDR'].sum()

# wants_spending = customer_transactions[
#     customer_transactions['Needs_Wants'] == 'Wants'
# ]['Total_Spent_IDR'].sum()

# col1, col2 = st.columns(2)

# total_spending = (
#     needs_spending +
#     wants_spending
# )

# needs_pct = (
#     needs_spending /
#     total_spending * 100
# )

# wants_pct = (
#     wants_spending /
#     total_spending * 100
# )

# with col1:
#     st.metric(
#         "Needs Spending",
#         f"{format_rupiah(needs_spending)} ({needs_pct:.1f}%)"
#     )

# with col2:
#     st.metric(
#         "Wants Spending",
#         f"{format_rupiah(wants_spending)} ({wants_pct:.1f}%)"
#     )

# st.subheader("🛒 Spending by Category")

# fig_category = px.bar(
#     category_spending,
#     x='Category',
#     y='Total_Spent_IDR',
#     text='Total_Spent_IDR'
# )

# fig_category.update_traces(
#     texttemplate='%{text:,.0f}',
#     textposition='outside'
# )

# fig_category.update_layout(
#     xaxis_title="Category",
#     yaxis_title="Total Spending (IDR)",
#     showlegend=False
# )

# st.plotly_chart(fig_category, use_container_width=True)

# category_spending['Formatted'] = category_spending['Total_Spent_IDR'].apply(format_rupiah)

# fig_category = px.bar(
#     category_spending,
#     x='Category',
#     y='Total_Spent_IDR',
#     text='Formatted'
# )

# top_category = category_spending.iloc[0]

# st.info(
#     f"📌 Top Spending Category: {top_category['Category']} "
#     f"({format_rupiah(top_category['Total_Spent_IDR'])})"
# )

# # ==================================================
# # TOP 10 CUSTOMERS
# # ==================================================

# st.subheader("🏆 Top 10 Financial Health Score")

# top10 = customer_df.nlargest(
#     10,
#     'Financial_Health_Score'
# )

# st.dataframe(
#     top10[
#         [
#             'Customer ID',
#             'Financial_Health_Score',
#             'Health_Grade'
#         ]
#     ],
#     use_container_width=True
# )