
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(
    page_title="Financial Fraud Monitoring",
    page_icon="🔍",
    layout="wide"
)

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "processed" / "fraud_train_sample.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df['trans_date_trans_time'] = pd.to_datetime(df['trans_date_trans_time'])
    return df

df = load_data()

st.title("Financial Transaction Fraud Monitoring")
st.write("Monitor transaction activity, suspicious patterns and fraud risk.")

total_transactions = len(df)
total_frauds = int(df['is_fraud'].sum())
fraud_rate = total_frauds / total_transactions * 100
high_risk = int((df['risk_category'] == 'High').sum())

st.markdown("""
<style>
.kpi-card {
    background-color: #172554;
    padding: 22px;
    border-radius: 12px;
    text-align: center;
    color: white;
    border: 1px solid #334155;
}
.kpi-title {
    font-size: 15px;
    color: #cbd5e1;
}
.kpi-value {
    font-size: 30px;
    font-weight: bold;
    margin-top: 10px;
}
</style>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

kpis = [
    ("Total Transactions", f"{total_transactions:,}"),
    ("Confirmed Frauds", f"{total_frauds:,}"),
    ("Fraud Rate", f"{fraud_rate:.2f}%"),
    ("High-Risk Transactions", f"{high_risk:,}")
]

for col, (title, value) in zip([col1, col2, col3, col4], kpis):
    with col:
        st.markdown(
            f'<div class="kpi-card"><div class="kpi-title">{title}</div><div class="kpi-value">{value}</div></div>',
            unsafe_allow_html=True
        )

st.divider()
st.subheader("Transaction Distribution")

fraud_counts = df['is_fraud'].value_counts().reindex([0, 1], fill_value=0)
fraud_counts.index = ['Legitimate', 'Fraud']

fig, ax = plt.subplots()
fraud_counts.plot(kind='bar', ax=ax)
ax.set_ylabel("Number of Transactions")
ax.set_xlabel("Transaction Type")
ax.tick_params(axis='x', rotation=0)
st.pyplot(fig)
plt.close(fig)

st.dataframe(
    fraud_counts.rename("Transactions").reset_index(),
    use_container_width=True,
    hide_index=True
)

st.divider()
st.subheader("Fraud Rate by Merchant Category")

category_fraud = df.groupby('category').agg(
    total_transactions=('is_fraud', 'count'),
    fraud_transactions=('is_fraud', 'sum')
)

category_fraud['fraud_rate'] = (
    category_fraud['fraud_transactions'] /
    category_fraud['total_transactions'] * 100
)

category_fraud = category_fraud.sort_values('fraud_rate', ascending=False)

fig, ax = plt.subplots(figsize=(10, 5))
category_fraud['fraud_rate'].plot(kind='bar', ax=ax)
ax.set_ylabel("Fraud Rate (%)")
ax.set_xlabel("Merchant Category")
ax.tick_params(axis='x', rotation=45)
plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.dataframe(category_fraud, use_container_width=True)

st.divider()
st.subheader("Hourly Fraud Trends")

hourly_fraud = (
    df[df['is_fraud'] == 1]
    .groupby('hour')
    .size()
    .reindex(range(24), fill_value=0)
)

fig, ax = plt.subplots(figsize=(10, 5))
hourly_fraud.plot(kind='bar', ax=ax)
ax.set_xlabel("Hour of Day")
ax.set_ylabel("Number of Fraud Transactions")
ax.set_xticks(range(24))
ax.set_xticklabels(range(24), rotation=0)
plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()
st.subheader("Transaction Risk Distribution")

risk_counts = df['risk_category'].value_counts().reindex(
    ['Low', 'Medium', 'High'], fill_value=0
)

fig, ax = plt.subplots()
risk_counts.plot(kind='bar', ax=ax)
ax.set_xlabel("Risk Category")
ax.set_ylabel("Number of Transactions")
ax.tick_params(axis='x', rotation=0)
st.pyplot(fig)
plt.close(fig)

st.dataframe(
    risk_counts.rename("Transactions").reset_index(),
    use_container_width=True,
    hide_index=True
)

st.divider()
st.subheader("High-Risk Transaction Alerts")

high_risk_alerts = df[df['risk_category'] == 'High'].copy()

high_risk_alerts = high_risk_alerts.sort_values(
    'risk_score', ascending=False
)

alert_columns = [
    'trans_date_trans_time',
    'merchant',
    'category',
    'amt',
    'risk_score',
    'risk_category',
    'is_fraud'
]

st.dataframe(
    high_risk_alerts[alert_columns].head(100),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "High risk indicates rule-based flags and does not automatically confirm fraud."
)
