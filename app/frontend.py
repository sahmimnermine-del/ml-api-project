import streamlit as st
import requests

st.title("Heart Disease Risk Prediction")

# Inputs utilisateur
age = st.number_input("Age", min_value=1, max_value=120, value=50)
sex = st.selectbox("Sex", ["M", "F"])
chest_pain = st.selectbox("ChestPainType", ["ATA", "NAP", "ASY", "TA"])
resting_bp = st.number_input("RestingBP", value=120)
cholesterol = st.number_input("Cholesterol", value=200)
fasting_bs = st.selectbox("FastingBS", [0, 1])
resting_ecg = st.selectbox("RestingECG", ["Normal", "ST", "LVH"])
max_hr = st.number_input("MaxHR", value=150)
exercise_angina = st.selectbox("ExerciseAngina", ["Y", "N"])
oldpeak = st.number_input("Oldpeak", value=1.0)
st_slope = st.selectbox("ST_Slope", ["Up", "Flat", "Down"])

# Bouton de prédiction
if st.button("Predict"):
    # Appel API FastAPI
    url = "http://127.0.0.1:8000/predict"
    data = {
        "Age": age,
        "Sex": sex,
        "ChestPainType": chest_pain,
        "RestingBP": resting_bp,
        "Cholesterol": cholesterol,
        "FastingBS": fasting_bs,
        "RestingECG": resting_ecg,
        "MaxHR": max_hr,
        "ExerciseAngina": exercise_angina,
        "Oldpeak": oldpeak,
        "ST_Slope": st_slope
    }
    response = requests.post(url, json=data)
    if response.status_code == 200:
        res = response.json()
        st.success(f"Risk: {res['risk']}, Probability: {res['probability']:.2f}")
    else:
        st.error("API Error")
