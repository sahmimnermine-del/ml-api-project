from fastapi import FastAPI
from app.routes.predict import router

app = FastAPI(title="ML Prediction API")

app.include_router(router)

@app.get("/")
def root():
    return {"status": "API is running"}
