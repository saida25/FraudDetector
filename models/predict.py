import joblib  
import numpy as np  

class FraudDetector:  
    def __init__(self, model_path='models/fraud_model.pkl'):  
        self.model = joblib.load(model_path)  
    
    def predict(self, transaction_data):  
        # Returns: 1 (fraud), 0 (legit)  
        pred = self.model.predict([transaction_data])  
        return 1 if pred == -1 else 0  # IsolationForest returns -1 for anomalies  
    
    def predict_proba(self, transaction_data):  
        decision_score = self.model.decision_function([transaction_data])  
        # Convert to probability-like score (0-1)  
        return 1 / (1 + np.exp(-decision_score))  

# Example usage  
if __name__ == '__main__':  
    detector = FraudDetector()  
    sample_transaction = df.iloc[0].drop('Class').values  
    print(f"Fraud Probability: {detector.predict_proba(sample_transaction):.2%}")  