"""Tests de l'API — étape 2 (corrigé).

Le TestClient doit être utilisé avec `with` pour que le lifespan
de FastAPI se déclenche et charge le modèle au démarrage.
Sans `with`, le modèle reste à None et /predict répond 503.

Lance avec : pytest
"""

from fastapi.testclient import TestClient

from app.main import app

VALID_CUSTOMER = {
    "gender": "Female",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "tenure": 1,
    "PhoneService": "No",
    "MultipleLines": "No phone service",
    "InternetService": "DSL",
    "OnlineSecurity": "No",
    "OnlineBackup": "Yes",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "No",
    "StreamingMovies": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 29.85,
    "TotalCharges": 29.85,
}


def test_health():
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["model_loaded"] is True


def test_predict_valid():
    with TestClient(app) as client:
        response = client.post("/predict", json=VALID_CUSTOMER)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["churn"], bool)
    assert 0.0 <= data["probability"] <= 1.0
    assert data["model_version"]


def test_predict_invalid():
    # tenure négatif : Pydantic doit rejeter avec 422.
    bad = {**VALID_CUSTOMER, "tenure": -1}
    with TestClient(app) as client:
        response = client.post("/predict", json=bad)
    assert response.status_code == 422
