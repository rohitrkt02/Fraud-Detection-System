# 🛡️ Fraud Detection System using Machine Learning

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red.svg)
![scikit-learn](https://img.shields.io/badge/ML-Scikit--Learn-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

> A Machine Learning–powered web app that predicts whether an online transaction is **Fraudulent** or **Non-Fraudulent**, built using **Python, Scikit-Learn, and Streamlit**.

---

## 🌍 Project Overview

Online transaction frauds are a major concern in e-commerce.  
This project uses **Machine Learning classification models** to detect suspicious transactions based on transaction data such as:

- Account Age  
- Transaction Amount  
- Payment Method  
- Product Category  
- Customer Age  
- Device Used  
- Quantity  
- Transaction Hour  

---

## ⚙️ Features

✅ Clean and modern **Streamlit web app**  
✅ Supports real-time user input for transaction details  
✅ Predicts fraud with probability confidence  
✅ **Light-themed UI** for better readability  
✅ Pre-trained ML model using **Random Forest / Logistic Regression**  
✅ Ready for **deployment on GitHub + Streamlit Cloud / Render / HuggingFace Spaces**

---

## 🧰 Tech Stack

| Layer | Technology Used |
|-------|------------------|
| **Frontend / UI** | Streamlit (with custom CSS) |
| **Backend / ML Model** | Python, Scikit-Learn, Pandas, NumPy |
| **Visualization (EDA)** | Matplotlib, Seaborn |
| **Deployment** | Streamlit Cloud / Render / HuggingFace Spaces |

---

## 🧩 Project Structure

```
Fraud-Detection-System/
│
├── app_streamlit.py                   # Streamlit frontend + backend logic
├── app_flask.py                       # Flask version (optional)
├── model.pkl                          # Trained ML model file
├── scaler.pkl                         # Trained StandardScaler for normalization
├── Fraudulent_E-Commerce_Transaction_Data_2.csv   # Dataset used
├── requirements.txt                   # Dependencies list
├── README.md                          # Project documentation (this file)
└── notebook/
    └── Fraud_detection.ipynb          # Jupyter Notebook with model training
```

---

## 🚀 Getting Started (Run Locally)

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/rohitrkt02/Fraud-Detection-System.git
cd Fraud-Detection-System
```

### 2️⃣ Create and Activate Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate    # For Windows
# or
source venv/bin/activate # For Mac/Linux
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Streamlit App
```bash
streamlit run app_streamlit.py
```

✅ The app will open automatically in your browser (usually at http://localhost:8501).

---

## 🌐 Deployment on Streamlit Cloud

1. Push your project to GitHub.  
2. Go to **[Streamlit Cloud](https://share.streamlit.io)**.  
3. Click **“New app” → Connect your GitHub repo**.  
4. Choose `app_streamlit.py` as the entry point.  
5. Deploy 🚀  

---

## 📊 Model Training Summary

The dataset is preprocessed using:
- Label Encoding for categorical variables  
- StandardScaler for normalization  
- Train-Test Split (80/20)  

Evaluated multiple models:
- Logistic Regression  
- Random Forest  
- KNN  
- Naive Bayes  
- SVM  

🎯 **Best performing model is stored as `model.pkl`** for inference in the Streamlit app.

---

## 🧠 Sample Model Input

| Feature | Example Value |
|----------|----------------|
| Account Age Days | 365 |
| Transaction Amount | 250.50 |
| Device Used | Mobile |
| Payment Method | Credit Card |
| Product Category | Electronics |
| Quantity | 1 |
| Customer Age | 28 |
| Transaction Hour | 15 |

---

## 🖥️ UI Preview

A modern, minimal light-theme dashboard with interactive dropdowns and prediction results.

*(You can attach screenshots or a GIF preview here if available.)*

---

## 👨‍💻 Author

**Rohit Kumar Gupta**  
💼 Aspiring Data Scientist & Full-Stack Developer  
📧 rohitkumargupta502@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/rohit-kumar-gupta-b1a6a0252) • [GitHub](https://github.com/rohitrkt02)

---

## 🧾 License

This project is licensed under the **MIT License**.  
Feel free to fork and improve it 💡

---

## ⭐ Acknowledgment

Special thanks to the **open-source community** and **Streamlit** for providing an easy way to deploy ML models with elegant UIs.

---

### ▶️ (Optional) Add a Live Demo Link

Once deployed, you can add a badge like this:
```markdown
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-url.streamlit.app)
```
Replace `https://your-app-url.streamlit.app` with your actual deployment link.
