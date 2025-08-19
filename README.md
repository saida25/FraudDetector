# 🛡️ Credit Card Fraud Detection Project

## 📌 Overview

This project implements a **Credit Card Fraud Detection System** using **anomaly detection techniques**.
The solution leverages **Isolation Forest** and **SMOTE (Synthetic Minority Oversampling Technique)** to detect suspicious transactions and mitigate the class imbalance problem inherent in fraud datasets.

The project includes:

* **Model training pipeline** with SMOTE and Isolation Forest
* **Prediction API** built with Flask
* **Custom Python class (`FraudDetector`)** for easy integration
* **Endpoints for fraud probability estimation**

---

## 🚀 Features

* **Train** an Isolation Forest model on imbalanced transaction data
* **Handle imbalance** using SMOTE
* **Predict fraud likelihood** for a given transaction
* **REST API** to serve predictions
* **Lightweight & modular**: easy to integrate into existing systems

---

## 📂 Project Structure

```
fraud-detection/
│── models/
│   └── fraud_model.pkl        # Trained Isolation Forest model
│── app.py                     # Flask API for predictions
│── train.py                   # Model training script
│── predict.py                  # FraudDetector class
│── requirements.txt           # Dependencies
│── README.md                  # Project documentation
```

---

## ⚙️ Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/fraud-detection.git
   cd fraud-detection
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

---

## 🏋️ Training the Model

Run the training script to build and save the model:

```bash
python train.py
```

This will:

* Apply **SMOTE** to rebalance fraud vs. non-fraud classes
* Train an **Isolation Forest** model
* Save the trained model to `models/fraud_model.pkl`

---

## 🔍 Usage

### 1. Python Class Usage

```python
from models.predict import FraudDetector

# Initialize detector
detector = FraudDetector('models/fraud_model.pkl')

# Example: transaction data (list/array of features)
sample_transaction = [200, 0.5, 1.2, 0.0, 3.4, ...]  

# Predict fraud (1 = fraud, 0 = legit)
print(detector.predict(sample_transaction))

# Get fraud probability
print(detector.predict_proba(sample_transaction))
```

---

### 2. REST API Usage

Start the Flask server:

```bash
python app.py
```

Send a request to the prediction endpoint:

```bash
curl -X POST http://127.0.0.1:5000/predict \
     -H "Content-Type: application/json" \
     -d '[200, 0.5, 1.2, 0.0, 3.4, ...]'
```

Response:

```json
{
  "fraud_probability": 0.87
}
```

---

## 🛠️ Technologies Used

* **Python 3.9+**
* **scikit-learn** (Isolation Forest)
* **imbalanced-learn (SMOTE)**
* **Flask** (API layer)
* **Joblib** (model persistence)
* **NumPy / Pandas** (data handling)

