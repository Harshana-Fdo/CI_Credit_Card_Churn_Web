# app.py
import streamlit as st
import joblib
import numpy as np
import streamlit.components.v1 as components

# Load model and scaler
model = joblib.load("model/rf_model.pkl")
scaler = joblib.load("model/scaler (8).pkl")

# Load and render HTML page (e.g., banner or title section)
with open("index.html", 'r') as f:
    html_data = f.read()
components.html(html_data, height=150)

# Sidebar Inputs
st.sidebar.header("🧾 Enter Customer Information")

# --- Categorical Inputs ---
gender = st.sidebar.selectbox("Gender", ['F', 'M'])
gender_map = {'F': 0, 'M': 1}
gender_encoded = gender_map[gender]

education = st.sidebar.selectbox("Education Level", ['Uneducated', 'College', 'Graduate', 'Doctorate', 'High School', 'Unknown'])
edu_map = {'Uneducated': 0, 'College': 1, 'Graduate': 2, 'Doctorate': 3, 'High School': 4, 'Unknown': 5}
edu_encoded = edu_map[education]

marital = st.sidebar.selectbox("Marital Status", ['Married', 'Single', 'Divorced', 'Unknown'])
marital_map = {'Married': 0, 'Single': 1, 'Divorced': 2, 'Unknown': 3}
marital_encoded = marital_map[marital]

income = st.sidebar.selectbox("Income Category", ['Less than $40K', '$40K - $60K', '$60K - $80K', '$80K - $120K', '$120K +', 'Unknown'])
income_map = {'Less than $40K': 0, '$40K - $60K': 1, '$60K - $80K': 2, '$80K - $120K': 3, '$120K +': 4, 'Unknown': 5}
income_encoded = income_map[income]

card = st.sidebar.selectbox("Card Category", ['Blue', 'Silver', 'Gold', 'Platinum'])
card_map = {'Blue': 0, 'Silver': 1, 'Gold': 2, 'Platinum': 3}
card_encoded = card_map[card]

# --- Numerical Inputs ---
age = st.sidebar.number_input("Customer Age", 18, 100)
dep_count = st.sidebar.number_input("Dependent Count", 0, 10)
months_on_book = st.sidebar.number_input("Months on Book", 0, 100)
relationship_count = st.sidebar.number_input("Total Relationship Count", 0, 10)
inactive_months = st.sidebar.number_input("Months Inactive (12 months)", 0, 12)
contact_count = st.sidebar.number_input("Contacts Count (12 months)", 0, 20)
credit_limit = st.sidebar.number_input("Credit Limit", 0.0, 100000.0)
revolving_bal = st.sidebar.number_input("Total Revolving Balance", 0.0, 50000.0)
open_to_buy = st.sidebar.number_input("Average Open to Buy", 0.0, 100000.0)
amt_chg = st.sidebar.number_input("Total Amount Change Q4-Q1", 0.0, 5.0)
trans_amt = st.sidebar.number_input("Total Transaction Amount", 0, 10000)
trans_ct = st.sidebar.number_input("Total Transaction Count", 0, 500)
ct_chg = st.sidebar.number_input("Total Count Change Q4-Q1", 0.0, 5.0)
util_ratio = st.sidebar.number_input("Average Utilization Ratio", 0.0, 1.0)

# --- Combine Features ---
input_data = np.array([[  
    age, gender_encoded, dep_count, edu_encoded, marital_encoded,
    income_encoded, card_encoded, months_on_book, relationship_count,
    inactive_months, contact_count, credit_limit, revolving_bal,
    open_to_buy, amt_chg, trans_amt, trans_ct, ct_chg, util_ratio
]])

# --- Predict ---
if st.sidebar.button("🔎 Predict"):
    scaled_input = scaler.transform(input_data)
    prediction = model.predict(scaled_input)[0]

    if prediction == 1:
        st.error("❌ This customer is likely to churn!")
    else:
        st.success("✅ This customer is NOT likely to churn.")
