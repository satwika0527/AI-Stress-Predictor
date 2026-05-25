import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("stress_model.pkl", "rb"))

# Title
st.title("🧠 AI Student Stress Predictor")

st.write("Enter your daily lifestyle details")

# User Inputs
name = st.text_input("Enter your name")

sleep = st.slider("Sleep Hours", 0, 12, 6)

screen = st.slider("Screen Time (hours)", 0, 15, 5)

study = st.slider("Study Hours", 0, 15, 4)

water = st.slider("Water Intake (glasses)", 0, 15, 5)

# Prediction Button
if st.button("Predict Stress Level"):

    input_data = np.array([[sleep, screen, study, water]])

    prediction = model.predict(input_data)

    result = prediction[0]

    st.subheader(f"{name}'s Result")

    if result == "Low":
        st.success("😄 Low Stress")

    elif result == "Medium":
        st.warning("😐 Medium Stress")

    else:
        st.error("😫 High Stress")

    st.write("## Suggestions")

    if result == "High":
        st.error("⚠ Take proper sleep and reduce screen time")

    elif result == "Medium":
        st.warning("⚠ Maintain balance between study and health")

    else:
        st.success("✅ Keep maintaining a healthy lifestyle")