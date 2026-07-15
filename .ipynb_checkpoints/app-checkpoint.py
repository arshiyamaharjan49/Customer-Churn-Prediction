import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("churn_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.title("Customer Churn Prediction")

st.write("Predict whether a customer will leave the company.")

# Inputs

gender = st.selectbox("Gender", ["Female", "Male"])

senior = st.selectbox("Senior Citizen", [0,1])

partner = st.selectbox("Partner", ["Yes","No"])

dependents = st.selectbox("Dependents", ["Yes","No"])

tenure = st.number_input("Tenure (months)", 0, 100)

phone = st.selectbox("Phone Service", ["Yes","No"])

multiple = st.selectbox("Multiple Lines", ["Yes","No","No phone service"])

internet = st.selectbox(
    "Internet Service",
    ["DSL","Fiber optic","No"]
)

security = st.selectbox(
    "Online Security",
    ["Yes","No","No internet service"]
)

backup = st.selectbox(
    "Online Backup",
    ["Yes","No","No internet service"]
)

device = st.selectbox(
    "Device Protection",
    ["Yes","No","No internet service"]
)

tech = st.selectbox(
    "Tech Support",
    ["Yes","No","No internet service"]
)

streamtv = st.selectbox(
    "Streaming TV",
    ["Yes","No","No internet service"]
)

streammovies = st.selectbox(
    "Streaming Movies",
    ["Yes","No","No internet service"]
)

contract = st.selectbox(
    "Contract",
    ["Month-to-month","One year","Two year"]
)

paperless = st.selectbox(
    "Paperless Billing",
    ["Yes","No"]
)

payment = st.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

monthly = st.number_input("Monthly Charges")

total = st.number_input("Total Charges")


# Convert inputs
mapping = {
    "Female":0,
    "Male":1,
    "No":0,
    "Yes":1
}


if st.button("Predict Churn"):

    data = np.array([
        mapping[gender],
        senior,
        mapping[partner],
        mapping[dependents],
        tenure,
        mapping[phone],
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        mapping[paperless],
        0,
        monthly,
        total
    ]).reshape(1,-1)


    data = scaler.transform(data)

    prediction = model.predict(data)


    if prediction[0] == 1:
        st.error("Customer is likely to churn ❌")
    else:
        st.success("Customer is likely to stay ✅")