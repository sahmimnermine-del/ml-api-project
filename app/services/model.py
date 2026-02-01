import joblib

model = joblib.load("model.pkl")

def predict_risk(features):
    proba = model.predict_proba([features])[0][1]
    return proba
