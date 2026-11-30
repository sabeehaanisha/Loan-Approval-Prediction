
import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load('loan_approval_model.pkl')

st.title("Loan Approval Prediction System")
st.write("Enter Applicant Information Below")

# Applicant Information
gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
dependents = st.selectbox(
    "Dependents", ["0", "1", "2", "3+"]
)
education = st.selectbox(
    "Education", ["Graduate", "Not Graduate"]
)
self_employed = st.selectbox(
    "Self Employed", ["Yes", "No"]
)

income = st.number_input(
    "Applicant Income", min_value=0
)
co_income = st.number_input(
    "Coapplicant Income", min_value=0
)
loan_amount = st.number_input(
    "Loan Amount", min_value=1
)
loan_term = st.selectbox(
    "Loan Amount Term", [360, 180, 120, 60, 36]
)
credit_history = st.selectbox(
    "Credit History", [1.0, 0.0]
)
property_area = st.selectbox(
    "Property Area",
    ["Urban", "Semiurban", "Rural"]
)

# Prediction Button
if st.button("Predict Loan Status"):

    input_data = pd.DataFrame([{
        'Gender': gender,
        'Married': married,
        'Dependents': dependents,
        'Education': education,
        'Self_Employed': self_employed,
        'ApplicantIncome': income,
        'CoapplicantIncome': co_income,
        'LoanAmount': loan_amount,
        'Loan_Amount_Term': loan_term,
        'Credit_History': credit_history,
        'Property_Area': property_area
    }])

    prediction = model.predict(input_data)

    if prediction[0] == 'Y':
        st.success("Loan Status: Approved")
    else:
        st.error("Loan Status: Rejected")

st.caption("For educational purposes only.")
