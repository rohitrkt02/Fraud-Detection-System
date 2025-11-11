from flask import Flask, request, render_template_string
import pandas as pd
import numpy as np
import joblib
import os

app = Flask(__name__)

MODEL_PATH = 'model.pkl'
SCALER_PATH = 'scaler.pkl'

def load_model_and_scaler():
    if not os.path.exists(MODEL_PATH) or not os.path.exists(SCALER_PATH):
        raise FileNotFoundError("Model or Scaler not found. Please place model.pkl and scaler.pkl in the same folder.")
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return model, scaler

HTML_TEMPLATE = """
<!doctype html>
<title>Fraud Detection</title>
<h1>💳 Fraud Detection System</h1>
<form method="POST" action="/predict">
  <label>Account Age Days:</label><input type="number" step="any" name="Account Age Days"><br>
  <label>Transaction Amount:</label><input type="number" step="any" name="Transaction Amount"><br>
  <label>Device Used (0=Desktop,1=Mobile,2=Tablet):</label><input type="number" name="Device_Used"><br>
  <label>Payment Method (0=PayPal,1=Credit Card,2=Debit Card,3=Other):</label><input type="number" name="Payment_Method"><br>
  <label>Product Category (0=Clothing,1=Electronics,2=Health&Beauty,3=Home&Garden,4=Toys&Games):</label><input type="number" name="Product_Category"><br>
  <label>Quantity:</label><input type="number" step="any" name="Quantity"><br>
  <label>Customer Age:</label><input type="number" step="any" name="Customer Age"><br>
  <label>Transaction Hour:</label><input type="number" step="any" name="Transaction Hour"><br><br>
  <input type="submit" value="Predict">
</form>
{% if prediction %}
  <h2>Result: {{ prediction }}</h2>
{% endif %}
"""

@app.route('/', methods=['GET'])
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/predict', methods=['POST'])
def predict():
    model, scaler = load_model_and_scaler()

    try:
        data = [float(request.form[field]) for field in [
            'Account Age Days','Transaction Amount','Device_Used','Payment_Method',
            'Product_Category','Quantity','Customer Age','Transaction Hour'
        ]]
    except Exception:
        return render_template_string(HTML_TEMPLATE, prediction="❌ Invalid Input")

    df = pd.DataFrame([data], columns=[
        'Account Age Days','Transaction Amount','Device_Used','Payment_Method',
        'Product_Category','Quantity','Customer Age','Transaction Hour'
    ])
    scaled = scaler.transform(df)
    pred = model.predict(scaled)[0]
    result = "✅ Non-Fraudulent" if pred == 0 else "❗ Fraudulent"
    return render_template_string(HTML_TEMPLATE, prediction=result)

if __name__ == '__main__':
    app.run(debug=True)
