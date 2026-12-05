# Financial Transaction Fraud Pattern Analysis

## Project Overview
This project analyzes financial transactions to identify suspicious activities and detect potential fraud patterns using Python, SQL, and Streamlit.

## Objectives
- Analyze large-scale financial transaction data.
- Identify unusual transaction amounts using IQR and Z-score.
- Detect suspicious transaction patterns using rule-based indicators.
- Analyze transaction velocity and time-based fraud trends.
- Build an interactive fraud monitoring dashboard.

## Dataset
Source: Kaggle - Credit Card Fraud Detection

The dataset contains:
- Training transactions: 1,296,675
- Testing transactions: 555,719
- Target variable: is_fraud

## Technology Stack
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- SQLite
- Streamlit

## Project Structure
- data/raw: Original datasets
- data/processed: Cleaned dataset
- notebooks: Data inspection and EDA
- sql: SQL analysis queries
- app: Streamlit dashboard
- fraud_analysis.db: SQLite database
- requirements.txt: Python dependencies

## Analysis and Methodology
1. Data inspection and cleaning
2. Exploratory Data Analysis
3. Transaction time and velocity analysis
4. IQR and Z-score anomaly detection
5. Rule-based fraud indicators
6. Combined transaction risk scoring
7. SQL-based fraud analysis
8. Interactive dashboard development

## Dashboard Features
- Transaction overview and KPIs
- Fraud distribution
- Fraud rate by merchant category
- Hourly fraud trends
- Transaction risk distribution
- High-risk transaction alerts

## Important Note
The risk score is based on rule-based indicators. A high-risk transaction is not automatically a confirmed fraudulent transaction.

## Installation

Install the required libraries:

pip install -r requirements.txt

## Run the Dashboard

streamlit run app/app.py

## Project Status
Data analysis, SQL analysis, and dashboard development completed.
