import streamlit as st
import joblib
import numpy as np
import pandas as pd

# Load model and scaler
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

# Page config
st.set_page_config(page_title="Fraud Detection App", page_icon="🛡️", layout="wide")

# ---------- Custom Light Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
    background-color: #f7f9fb; /* Light grey-blue background */
    color: #1e293b;
}

/* App container */
[data-testid="stAppViewContainer"] {
    background-color: #f7f9fb;
}

/* Card styling */
.main-container {
    background: #ffffff;
    border-radius: 20px;
    padding: 2.5rem;
    box-shadow: 0 4px 20px rgba(0,0,0,0.08);
    margin-top: 1rem;
}

/* Headings */
h1 {
    text-align: center;
    color: #2563eb; /* Soft blue */
    margin-bottom: 10px;
}
h3, h2 {
    color: #0f172a;
}

/* Inputs */
.stNumberInput input, .stSelectbox select {
    background-color: #f1f5f9;
    color: #0f172a;
    border-radius: 8px;
    border: 1px solid #cbd5e1;
}
.stSlider {
    color: #2563eb !important;
}

/* Button */
.stButton>button {
    background: linear-gradient(90deg, #2563eb, #3b82f6);
    color: white;
    border: none;
    border-radius: 10px;
    height: 3em;
    font-weight: 600;
    transition: 0.3s;
}
.stButton>button:hover {
    transform: scale(1.03);
    background: linear-gradient(90deg, #1d4ed8, #2563eb);
}

/* Result boxes */
.result-card {
    border-radius: 15px;
    padding: 1.5rem;
    text-align: center;
    font-size: 1.2rem;
    color: white;
    margin-top: 20px;
}
.non-fraud {
    background: linear-gradient(90deg, #22c55e, #16a34a);
}
.fraud {
    background: linear-gradient(90deg, #ef4444, #dc2626);
}

/* Footer */
footer {
    text-align: center;
    color: #64748b;
    margin-top: 40px;
    font-size: 0.9em;
}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("<h1>🛍️ Fraud Detection System</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#475569;'>Use AI to predict whether a transaction is legitimate or fraudulent 🔍</p>", unsafe_allow_html=True)

# ---------- Main Container ----------
st.markdown('<div class="main-container">', unsafe_allow_html=True)
st.subheader("🔹 Enter Transaction Details")

col1, col2 = st.columns(2)

with col1:
    account_age_days = st.number_input("Account Age (Days)", min_value=0, max_value=5000, value=365)
    transaction_amount = st.number_input("Transaction Amount ($)", min_value=0.0, value=100.0, step=1.0)
    device_used = st.selectbox("Device Used", ["Desktop", "Mobile", "Tablet"])
    payment_method = st.selectbox("Payment Method", ["PayPal", "Credit Card", "Debit Card"])

with col2:
    product_category = st.selectbox("Product Category", ["Clothing", "Electronics", "Health & Beauty", "Home & Garden", "Toys & Games"])
    quantity = st.number_input("Quantity", min_value=1, max_value=50, value=1)
    customer_age = st.number_input("Customer Age", min_value=10, max_value=100, value=30)
    transaction_hour = st.slider("Transaction Hour (0–23)", 0, 23, 12)

# ---------- Encode categorical values ----------
device_map = {"Desktop": 0, "Mobile": 1, "Tablet": 2}
payment_map = {"PayPal": 0, "Credit Card": 2, "Debit Card": 3}
product_map = {"Clothing": 0, "Electronics": 1, "Health & Beauty": 2, "Home & Garden": 3, "Toys & Games": 4}

features = np.array([
    [
        account_age_days,
        transaction_amount,
        device_map[device_used],
        payment_map[payment_method],
        product_map[product_category],
        quantity,
        customer_age,
        transaction_hour
    ]
])

features_scaled = scaler.transform(features)

# ---------- Predict ----------
if st.button("🚀 Predict Fraud"):
    prediction = model.predict(features_scaled)
    prob = model.predict_proba(features_scaled)[0][1] if hasattr(model, "predict_proba") else None

    if prediction[0] == 0:
        st.markdown('<div class="result-card non-fraud">✅ This transaction is <b>Safe</b></div>', unsafe_allow_html=True)
        if prob is not None:
            st.markdown(f"<p style='text-align:center;color:#16a34a;'>Confidence: {(1 - prob)*100:.2f}%</p>", unsafe_allow_html=True)
    else:
        st.markdown('<div class="result-card fraud">🚨 This transaction is <b>Fraudulent</b></div>', unsafe_allow_html=True)
        if prob is not None:
            st.markdown(f"<p style='text-align:center;color:#dc2626;'>Confidence: {prob*100:.2f}%</p>", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ---------- Footer ----------
st.markdown("<footer>Developed with ❤️ by <b>Rohit Kumar Gupta</b> | Powered by Streamlit</footer>", unsafe_allow_html=True)
