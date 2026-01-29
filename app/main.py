from fastapi import FastAPI   # from fastapi import FastAPI

app = FastAPI(title="ML Prediction API")  # instance de l’API

@app.get("/")  
def root():    #
    return {"status": "API is running"}  
