# Telco Customer Churn Analysis & Retention Strategy 📶

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.2-150458?style=flat&logo=pandas)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.4-F7931E?style=flat&logo=scikit-learn)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32-FF4B4B?style=flat&logo=streamlit)

## 📌 Executive Summary
Analyzed 7,000+ customer records to identify leading drivers of churn in the telecommunications sector. Discovered that **month-to-month contracts** and **lack of tech support** contribute to significantly higher churn rates. Built a predictive XGBoost model and a dynamic Streamlit dashboard to operationalize these insights.

## 💼 Business Problem
Customer churn directly impacts recurring revenue and drives up acquisition costs. By identifying the key behavioral and demographic markers of high-risk customers, this project enables the business to deploy targeted retention campaigns, ultimately improving Customer Lifetime Value (LTV).

## 📊 Key Insights
* **Contract Type is King:** Customers on Month-to-Month contracts churn at a rate of 42.7%, compared to just 2.9% for Two-Year contracts.
* **The Danger Zone:** Over 50% of all customer churn occurs within the first 10 months of tenure.
* **Service Stickiness:** Customers who subscribe to additional services like Tech Support and Online Security are highly insulated from churn.

## 🚀 Project Structure
* `notebooks/01_churn_eda_and_insights.ipynb`: Comprehensive Exploratory Data Analysis and strategic insights.
* `notebooks/02_churn_prediction_model.ipynb`: XGBoost model predicting churn probability and extracting feature importance.
* `app.py`: Interactive Streamlit dashboard for KPI tracking and data filtering.

## 🛠️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/telco-customer-churn.git
   cd telco-customer-churn
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Jupyter Notebooks:**
   ```bash
   jupyter notebook
   ```

4. **Launch the Streamlit Dashboard:**
   ```bash
   streamlit run app.py
   ```

## 📈 Strategic Recommendations
1. **Incentivize Long-Term Contracts:** Offer targeted discounts to transition high-risk month-to-month users into 1-year commitments.
2. **Onboarding Focus:** Implement aggressive customer success check-ins during the first 6 months.
3. **Bundle Value-Adds:** Offer Tech Support and Online Security free for 3 months to increase early product stickiness.
