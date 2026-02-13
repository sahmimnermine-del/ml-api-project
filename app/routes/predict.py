from fastapi import APIRouter
from app.schemas import InputData, PredictionResponse
import joblib
import numpy as np
import pandas as pd

router = APIRouter()

# Charger le modèle et le scaler une seule fois
model = joblib.load("app/model.pkl")
scaler = joblib.load("app/scaler.pkl")

# Colonnes catégorielles à encoder (comme dans le notebook)
categorical_cols = ['Sex', 'ChestPainType', 'RestingECG', 'ExerciseAngina', 'ST_Slope']
@router.post("/predict", response_model=PredictionResponse)
def predict(data: InputData):

    # Convertir l'objet InputData en DataFrame
    df = pd.DataFrame([data.dict()])

    # Encoder les colonnes catégorielles (même méthode que le notebook)
    df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

    # Ajouter les colonnes manquantes avec des zéros (pour correspondre au modèle entraîné)
    for col in scaler.feature_names_in_:
        if col not in df.columns:
            df[col] = 0

    # Réordonner les colonnes comme à l'entraînement
    df = df[scaler.feature_names_in_]

    # Normaliser les données
    X_scaled = scaler.transform(df)

    # Prédiction
    pred = model.predict(X_scaled)[0]
    prob = model.predict_proba(X_scaled)[0][pred]

    # Construire la réponse
    risk = "High" if pred == 1 else "Low"
    return {
        "risk": risk,
        "probability": float(prob)
    }
