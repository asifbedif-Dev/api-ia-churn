# Mise en place du dépôt — api-ia-churn

Nom du dépôt proposé : `api-ia-churn`
Dataset : Telco Customer Churn — fichier `WA_Fn-UseC_-Telco-Customer-Churn.csv` à placer dans `data/raw/`

## 1. Créer le projet en local

```bash
mkdir api-ia-churn
cd api-ia-churn
python3 -m venv .venv
source .venv/bin/activate   # sur Windows : .venv\Scripts\activate
```

## 2. Structure des dossiers

```text
api-ia-churn/
├── app/
│   ├── __init__.py
│   └── main.py
├── data/
│   └── raw/
│       └── WA_Fn-UseC_-Telco-Customer-Churn.csv
├── models/
│   └── .gitkeep
├── tests/
│   ├── __init__.py
│   └── test_api.py
├── train.py
├── requirements.txt
├── Dockerfile
├── .gitignore
└── README.md
```

Crée-la avec :

```bash
mkdir -p app data/raw models tests
touch app/__init__.py tests/__init__.py models/.gitkeep
```

## 3. Fichiers de base

### `requirements.txt`

```text
fastapi
uvicorn
pydantic
scikit-learn
pandas
joblib
pytest
httpx
```

Installe avec :

```bash
pip install -r requirements.txt
```

### `.gitignore`

```text
.venv/
__pycache__/
*.pyc
models/*.joblib
data/raw/
.DS_Store
```

Note : on ignore `data/raw/` et les modèles entraînés, mais on garde le code et les scripts. Le dataset se re-télécharge depuis Kaggle.

### `README.md` (à compléter)

```markdown
# API IA — Prédiction de churn

API FastAPI qui prédit si un client télécom va résilier,
à partir du dataset Telco Customer Churn (Kaggle).

## Lancer en local

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Endpoints

- `GET /health` — état de l'API
- `POST /predict` — prédiction de churn
```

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
```

Lance et vérifie :

```bash
uvicorn app.main:app --reload
# puis ouvre http://127.0.0.1:8000/health et http://127.0.0.1:8000/docs
```

### `train.py` (squelette)

```python
# À compléter à l'étape 1 :
# 1. charger data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv
# 2. nettoyer, split train/test stratifié
# 3. entraîner baseline puis Random Forest / Gradient Boosting
# 4. évaluer avec le F1-score
# 5. sauvegarder le pipeline dans models/model.joblib
```

### `tests/test_api.py` (squelette)

```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
```

Lance avec :

```bash
pytest
```

## 4. Mettre sur GitHub

```bash
git init
git add .
git commit -m "Initial commit : squelette API IA churn"
```

Puis, sur github.com, crée un dépôt vide nommé `api-ia-churn` (sans README, sans .gitignore), et :

```bash
git remote add origin https://github.com/TON_PSEUDO/api-ia-churn.git
git branch -M main
git push -u origin main
```

Remplace `TON_PSEUDO` par ton pseudo GitHub.

## 5. Vérification avant de passer à l'étape 1

- [ ] `uvicorn app.main:app --reload` démarre sans erreur
- [ ] `GET /health` répond `{"status": "ok", ...}`
- [ ] `pytest` passe
- [ ] Le dépôt est poussé sur GitHub
- [ ] Le CSV est dans `data/raw/` (en local seulement, pas dans Git)

## Prochaine étape

Étape 1 du plan : explorer le dataset, entraîner la baseline, puis le modèle final, et sauvegarder le pipeline dans `models/model.joblib`.
