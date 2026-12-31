
import streamlit as st
import pandas as pd
import joblib
import json
import numpy as np

from mileage_preprocessing import MileageImputer

st.set_page_config(
    page_title="Toyota Price Predictor",
    page_icon="🚗"
)

@st.cache_resource
def load_model():
    return joblib.load('toyota_price_model.pkl')

model = load_model()

with open('options.json', encoding='utf-8') as f:
    options = json.load(f)

st.title("Toyota Price Predictor")
st.write("Predict Toyota car prices in Kazakhstan")

car_model = st.selectbox("Model", options['Model'])

year = st.number_input(
    "Production Year",
    min_value=1986,
    max_value=2026,
    value=2020
)

body_type = st.selectbox(
    "Body Type", options['body_type']
)

volume = st.number_input(
    "Engine Volume",
    min_value=0.0,
    max_value=10.0,
    value=2.5,
    step=0.1
)

fuel = st.selectbox("Fuel", options['fuel'])
gearbox = st.selectbox("Gearbox", options['gearbox'])
color = st.selectbox("Color", options['color'])
condition = st.selectbox("Condition", options['type'])

unknown_mileage = st.checkbox("Mileage is unknown")

if unknown_mileage:
    mileage = 0 if condition == 'новый' else np.nan
    mileage_missing = int(condition != 'новый')
else:
    mileage = st.number_input(
        "Mileage (km)",
        min_value=0,
        value=100000,
        step=1000
    )
    mileage_missing = 0

if st.button("Predict Price"):

    input_data = pd.DataFrame([{
        'Model': car_model,
        'car_age': 2026 - year,
        'body_type': body_type,
        'volume': volume,
        'fuel': fuel,
        'gearbox': gearbox,
        'mileage': mileage,
        'mileage_missing': mileage_missing,
        'color': color,
        'type': condition
    }])

    prediction = model.predict(input_data)[0]

    st.success(
        f"Estimated price: {prediction:,.0f} KZT"
    )

    st.caption("This is an estimated listing price.")
