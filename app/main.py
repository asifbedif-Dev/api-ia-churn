"""Étape 2 — API FastAPI qui sert le modèle de churn.

Lance avec (depuis la racine du dépôt, venv activé) :
    uvicorn app.main:app --reload

Endpoints :
    GET  /health  — état de l'API et du modèle
    POST /predict — prédiction de churn pour un client
    GET  /docs    — documentation interactive
"""

from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "model.joblib"
MODEL_VERSION = "logistic-regression-0.1.0"

model = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Charge le modèle une seule fois, au démarrage de l'API."""
    global model
    if MODEL_PATH.exists():
        model = joblib.load(MODEL_PATH)
    else:
        model = None
    yield
    model = None


app = FastAPI(title="API IA - Churn", lifespan=lifespan)


class CustomerFeatures(BaseModel):
    gender: Literal["Male", "Female"]
    SeniorCitizen: Literal[0, 1]
    Partner: Literal["Yes", "No"]
    Dependents: Literal["Yes", "No"]
    tenure: int = Field(ge=0, le=72)
    PhoneService: Literal["Yes", "No"]
    MultipleLines: Literal["Yes", "No", "No phone service"]
    InternetService: Literal["DSL", "Fiber optic", "No"]
    OnlineSecurity: Literal["Yes", "No", "No internet service"]
    OnlineBackup: Literal["Yes", "No", "No internet service"]
    DeviceProtection: Literal["Yes", "No", "No internet service"]
    TechSupport: Literal["Yes", "No", "No internet service"]
    StreamingTV: Literal["Yes", "No", "No internet service"]
    StreamingMovies: Literal["Yes", "No", "No internet service"]
    Contract: Literal["Month-to-month", "One year", "Two year"]
    PaperlessBilling: Literal["Yes", "No"]
    PaymentMethod: Literal[
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)",
    ]
    MonthlyCharges: float = Field(ge=0)
    TotalCharges: float = Field(ge=0)


class PredictionResponse(BaseModel):
    churn: bool
    probability: float
    model_version: str


@app.get("/health")
def health():
    return {
        "status": "ok",
        "model_loaded": model is not None,
        "model_version": MODEL_VERSION,
    }


@app.post("/predict", response_model=PredictionResponse)
def predict(features: CustomerFeatures):
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Modèle non chargé. Lance d'abord 'python train.py'.",
        )

    # Le pipeline contient le prétraitement : on lui donne les données brutes,
    # dans le même format que pendant l'entraînement.
    row = pd.DataFrame([features.model_dump()])
    prediction = int(model.predict(row)[0])
    probability = float(model.predict_proba(row)[0][1])

    return PredictionResponse(
        churn=bool(prediction),
        probability=round(probability, 4),
        model_version=MODEL_VERSION,
    )
