## Financial Management Dashboard ✨

Dashboard dapat diakses melalui:

https://financial-management-spqh2foobzdspqeoz9mvp5.streamlit.app/

## Setup Environment 

pip install -r requirements.txt
`
## Run Streamlit App

```bash
cd dashboard
streamlit run Financial_Dashboard.py
```

## Features

* Overview Dashboard
* Spending Behavior Analysis
* Financial Health Monitoring
* Recommendation Center
* Customer-Based Financial Insights

# Data Dictionary

## Original Features

| Column | Type | Description |
|----------|----------|----------|
| Customer ID | object | Unique customer identifier |
| Category | object | Product category |
| Item | object | Purchased item |
| Quantity | int | Number of purchased items |
| Price Per Unit | float | Price per unit (USD) |
| Total Spent | float | Total spending (USD) |
| Payment Method | object | Payment method |
| Location | object | Transaction location |
| Transaction Date | datetime | Transaction date |

## Engineered Features

| Column | Type | Description |
|----------|----------|----------|
| Price_Per_Unit_IDR | float | Price per unit converted to IDR |
| Total_Spent_IDR | float | Total spending converted to IDR |
| Financial_Category | object | Financial category mapping |
| Needs_Wants | object | Needs or Wants classification |
| YearMonth | period | Monthly period for trend analysis |
| z_score | float | Z-score used for anomaly detection |
| is_anomaly | bool | Anomaly detection result |