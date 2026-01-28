import streamlit as st
import requests
import os

# ==========================
# CONFIG (LOCAL + AWS SAFE)
# ==========================
API_HOST = os.getenv("API_HOST", "http://127.0.0.1:8000")
API_URL = f"{API_HOST}/predict"

st.set_page_config(
    page_title="Insurance Premium Predictor",
    layout="centered"
)

st.title("🛡️ Insurance Premium Category Predictor")
st.markdown("Enter your details below 👇")

# ==========================
# INPUTS (RAW USER DATA)
# ==========================
age = st.number_input("Age", min_value=1, max_value=119, value=45)
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7)

income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, value=5.0)

smoker = st.selectbox("Are you a smoker?", options=["Yes", "No"])
city = st.text_input("City", value="Mumbai")

occupation = st.selectbox(
    "Occupation",
    [
        "retired",
        "freelancer",
        "student",
        "government_job",
        "business_owner",
        "unemployed",
        "private_job"
    ]
)

# ==========================
# PREDICTION
# ==========================
if st.button("🔮 Predict Premium Category"):

    payload = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker == "Yes",
        "city": city,
        "occupation": occupation
    }

    try:
        response = requests.post(API_URL, json=payload, timeout=5)
        result = response.json()

        if response.status_code == 200:
            prediction = result["response"]

            st.success("✅ Prediction Successful")

            st.markdown(f"""
            ### 🏷️ Premium Category  
            **{prediction['predicted_category']}**

            ### 🎯 Confidence  
            **{prediction['confidence']:.2%}**
            """)

            st.markdown("### 📊 Class Probabilities")
            st.json(prediction["class_probabilities"])

        else:
            st.error("❌ API Error")
            st.json(result)

    except requests.exceptions.ConnectionError:
        st.error("🚫 Could not connect to FastAPI server")

    except requests.exceptions.Timeout:
        st.error("⏳ API request timed out")
