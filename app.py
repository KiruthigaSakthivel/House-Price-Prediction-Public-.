
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("house_price_model.pkl")

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Application title
st.title("🏠 House Price Prediction System")

st.write(
    "Enter the house details below to predict "
    "the approximate house price."
)

st.divider()

# User inputs
st.subheader("Enter Property Details")

with st.form("prediction_form"):

    medinc = st.number_input(
        "Median Income",
        min_value=0.5,
        max_value=15.0,
        value=5.0
    )

    houseage = st.number_input(
        "House Age",
        min_value=1.0,
        max_value=52.0,
        value=20.0
    )

    averooms = st.number_input(
        "Average Rooms",
        min_value=1.0,
        max_value=50.0,
        value=5.0
    )

    avebedrms = st.number_input(
        "Average Bedrooms",
        min_value=0.5,
        max_value=10.0,
        value=1.0
    )

    population = st.number_input(
        "Population",
        min_value=1.0,
        max_value=10000.0,
        value=1000.0
    )

    aveoccup = st.number_input(
        "Average Occupancy",
        min_value=1.0,
        max_value=20.0,
        value=3.0
    )

    latitude = st.number_input(
        "Latitude",
        min_value=32.0,
        max_value=42.0,
        value=34.0
    )

    longitude = st.number_input(
        "Longitude",
        min_value=-125.0,
        max_value=-114.0,
        value=-118.0
    )

    submit = st.form_submit_button("Predict House Price")

# Prediction
if submit:

    input_data = pd.DataFrame([{
        "MedInc": medinc,
        "HouseAge": houseage,
        "AveRooms": averooms,
        "AveBedrms": avebedrms,
        "Population": population,
        "AveOccup": aveoccup,
        "Latitude": latitude,
        "Longitude": longitude
    }])

    prediction = model.predict(input_data)

    predicted_price = prediction[0] * 100000

    st.success("Prediction Completed Successfully!")

    st.subheader("Predicted House Price")

    st.metric(
        label="Estimated Property Value",
        value=f"${predicted_price:,.2f}"
    )

    st.info(
        "This is an estimated price based on the "
        "California Housing dataset. It is not a "
        "professional property valuation."
    )
