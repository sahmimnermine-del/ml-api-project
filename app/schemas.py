from pydantic import BaseModel  # 1

class InputData(BaseModel):      # 2
    age: int                     # 3
    cholesterol: float           # 4
    blood_pressure: float        # 5

class PredictionResponse(BaseModel):  # 6
    risk: str                         # 7
    probability: float                # 8
