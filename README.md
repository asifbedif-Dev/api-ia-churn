
# API IA — Prédiction de churn

API FastAPI qui prédit si un client télécom va résilier,
à partir du dataset Telco Customer Churn (Kaggle).

## Démo en ligne

API déployée : https://api-ia-churn.onrender.com

- `GET /health` — état de l'API
- `POST /predict` — prédiction de churn
- `GET /docs` — documentation interactive

## Lancer en local

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
Endpoints
GET /health — état de l'API
POST /predict — prédiction de churn
### `app/main.py` (squelette)

```python
from fastapi import FastAPI

app = FastAPI(title="API IA - Churn")

@app.get("/health")
def health():
    return {"status": "ok", "model_version": "0.1.0"}

@app.post("/predict")
def predict():
    # À compléter à l'étape 2 : charger le modèle et valider l'entrée avec Pydantic
    return {"churn": False, "probability": 0.0}
Lance et vérifie :
uvicorn app.main:app --reload
# puis ouvre http://127.0.0.1:8000/health et http://127.0.0.1:8000/docs