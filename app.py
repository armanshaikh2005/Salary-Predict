import streamlit as st
import pandas as pd
import joblib

# Load saved model
model = joblib.load("model.pkl")

# Title
st.title("Salary Prediction App")

# Input
years = st.number_input("Enter Years of Experience", min_value=0.0, step=0.5)

# Prediction
if st.button("Predict Salary"):
    new_data = pd.DataFrame([[years]], columns=['Years of Experience'])
    predicted_salary = model.predict(new_data)
    st.success(f"Predicted Salary: {predicted_salary[0]:.2f}")