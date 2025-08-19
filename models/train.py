from sklearn.ensemble import IsolationForest  
from sklearn.model_selection import train_test_split  
from imblearn.over_sampling import SMOTE  
import joblib  

def train_model():  
    X = df.drop('Class', axis=1)  
    y = df['Class']  
    
    # Handle class imbalance  
    smote = SMOTE(sampling_strategy=0.1, random_state=42)  
    X_res, y_res = smote.fit_resample(X, y)  
    
    # Train Isolation Forest  
    model = IsolationForest(  
        n_estimators=150,  
        contamination=0.01,  # Expected fraud rate  
        random_state=42  
    )  
    model.fit(X_res)  
    
    # Save model  
    joblib.dump(model, 'models/fraud_model.pkl')  

if __name__ == '__main__':  
    train_model()  