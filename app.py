import streamlit as st
import joblib
import numpy as np

model = joblib.load("models/fraud_model.pkl")

st.title("💳 Credit Card Fraud Detection")

st.write("Enter transaction feature values:")

features = []
for i in range(30):
    value = st.number_input(f"Feature V{i+1}", value=0.0)
    features.append(value)

if st.button("Check Transaction"):
    result = model.predict([features])[0]

    if result == 1:
        st.error("⚠️ Fraudulent Transaction Detected")
    else:
        st.success("✅ Transaction is Legitimate")
