
import streamlit as st
import pickle
import numpy as np

# Load Model
model = pickle.load(open("lung_cancer_model.pkl", "rb"))

st.title("🫁 Lung Cancer Prediction App")

st.write("Enter patient details to predict lung cancer risk")

# User Inputs
age = st.number_input("Age", 1, 100, 30)
smokes = st.number_input("Smokes (Cigarettes per day)", 0, 50, 0)
areaq = st.slider("Air Quality (AreaQ)", 1, 10, 5)
alkhol = st.number_input("Alcohol Consumption", 0, 10, 0)

# Prediction
if st.button("Predict"):

    input_data = np.array([[age, smokes, areaq, alkhol]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ High Risk of Lung Cancer")
    else:
        st.success("✅ Low Risk of Lung Cancer")