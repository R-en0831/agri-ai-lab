from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

# Create FastAPI application
app = FastAPI(title="Agri AI Lab API")

# Load trained model
MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "risk_model.pkl"
model = joblib.load(MODEL_PATH)


# Define input data
class FarmData(BaseModel):
    temperature: float = Field(ge=-50, le=60)
    humidity: float = Field(ge=0, le=100)
    soil_moisture: float = Field(ge=0, le=100)


# Health check endpoint
@app.get("/")
def home():
    return {"message": "Agri AI Lab API is running"}


# Prediction endpoint
@app.post("/predict")
def predict(data: FarmData):

    # Convert input to DataFrame
    input_data = pd.DataFrame([{
        "temperature": data.temperature,
        "humidity": data.humidity,
        "soil_moisture": data.soil_moisture
    }])

    # Predict agricultural risk
    prediction = model.predict(input_data)[0]

    # Return prediction result
    return {
        "risk": int(prediction),
        "risk_level": "HIGH" if prediction == 1 else "LOW"
    }