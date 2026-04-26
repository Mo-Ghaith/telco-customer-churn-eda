import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Telco Churn Dashboard", page_icon="📶", layout="wide")

st.title("📶 Telco Customer Churn Dashboard")
st.markdown("Explore customer churn metrics and insights based on the Telco Customer Churn dataset.")

@st.cache_data
def load_data():
    df = pd.read_csv('data/raw/Telco-Customer-Churn.csv')
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce').fillna(0)
    df['Churn_Numeric'] = df['Churn'].map({'Yes': 1, 'No': 0})
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("Data file not found. Please ensure `data/raw/Telco-Customer-Churn.csv` exists.")
    st.stop()

# Sidebar filters
st.sidebar.header("Filter Data")
contract_filter = st.sidebar.multiselect("Contract Type", options=df['Contract'].unique(), default=df['Contract'].unique())
df_filtered = df[df['Contract'].isin(contract_filter)]

# Top KPIs
col1, col2, col3 = st.columns(3)
churn_rate = df_filtered['Churn_Numeric'].mean() * 100
avg_tenure = df_filtered['tenure'].mean()
avg_monthly = df_filtered['MonthlyCharges'].mean()

col1.metric("Filtered Churn Rate", f"{churn_rate:.1f}%")
col2.metric("Filtered Avg Tenure", f"{avg_tenure:.1f} Months")
col3.metric("Filtered Avg Monthly", f"${avg_monthly:.2f}")

st.divider()

# Charts
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Churn Rate by Contract Type (All Data)")
    churn_contract = df.groupby('Contract')['Churn_Numeric'].mean().reset_index()
    fig1 = px.bar(churn_contract, x='Contract', y='Churn_Numeric', color='Contract', text_auto='.1%', labels={'Churn_Numeric': 'Churn Rate'})
    fig1.layout.yaxis.tickformat = ',.1%'
    st.plotly_chart(fig1, use_container_width=True)

with col_b:
    st.subheader("Tenure Distribution by Churn (All Data)")
    fig2 = px.histogram(df, x='tenure', color='Churn', barmode='overlay', nbins=36)
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Dataset Preview (Filtered)")
st.dataframe(df_filtered.head(100), use_container_width=True)
