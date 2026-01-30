from fastapi import APIRouter
from app.schemas import InputData, PredictionResponse

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
def predict(data: InputData):
    return {
        "risk": "high",
        "probability": 0.85
    }
