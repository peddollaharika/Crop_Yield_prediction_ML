import sys
import sklearn

print("Python:", sys.executable)
print("Scikit-learn:", sklearn.__version__)

import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# Load trained pipeline
# -----------------------------
model = joblib.load("crop_y_pipeline.pkl")

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Crop Yield Prediction",
    page_icon="🌾",
    layout="centered"
)

st.title("🌾 Crop Yield Prediction")
st.write("Enter the crop details below to predict the crop yield.")

st.divider()

# -----------------------------
# Input Fields
# -----------------------------

region = st.selectbox(
    "Region",
    ["East", "North", "South", "West"]
)

soil = st.selectbox(
    "Soil Type",
    ["Clay", "Loam", "Peaty", "Sandy", "Silty"]
)

weather = st.selectbox(
    "Weather Condition",
    ["Sunny", "Cloudy", "Rainy"]
)

crop = st.selectbox(
    "Crop",
    ["Rice", "Wheat", "Maize", "Barley", "Cotton", "Soybean"]
)

rainfall = st.number_input(
    "Rainfall (mm)",
    min_value=0.0,
    value=500.0
)

temperature = st.number_input(
    "Temperature (°C)",
    value=25.0
)

fertilizer = st.selectbox(
    "Fertilizer Used",
    [0, 1]
)

irrigation = st.selectbox(
    "Irrigation Used",
    [0, 1]
)

days = st.number_input(
    "Days to Harvest",
    min_value=1,
    value=120
)

# -----------------------------
# Prediction
# -----------------------------

if st.button("Predict Crop Yield"):

    input_df = pd.DataFrame({
        "Region":[region],
        "Soil_Type":[soil],
        "Crop":[crop],
        "Rainfall_mm":[rainfall],
        "Temperature_Celsius":[temperature],
        "Fertilizer_Used":[fertilizer],
        "Irrigation_Used":[irrigation],
        "Weather_Condition":[weather],
        "Days_to_Harvest":[days]
    })

    prediction = model.predict(input_df)

    st.success(
        f"🌾 Predicted Crop Yield : **{prediction[0]:.2f} tons/hectare**"
    )