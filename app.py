from flask import Flask, request, jsonify  
from models.predict import FraudDetector  

app = Flask(__name__)  
detector = FraudDetector()  

@app.route('/predict', methods=['POST'])  
def predict():  
    data = request.json  
    proba = detector.predict_proba(data)  
    return jsonify({'fraud_probability': float(proba)})  

if __name__ == '__main__':  
    app.run(debug=True)  