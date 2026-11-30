# Étape 2 — L'API FastAPI

## Ce que tu vas faire

1. Remplacer `app/main.py` par la version complète jointe.
2. Remplacer `tests/test_api.py` par la version complète jointe.
3. Vérifier `/health` et `/predict` en local, puis avec les tests.

## 1. Mets les fichiers dans ton dépôt

- `main.py` joint → `app/main.py` (remplace le squelette)
- `test_api.py` joint → `tests/test_api.py` (remplace le squelette)

Vérifie que le modèle est bien là :

```text
models/model.joblib
```

Si ce fichier manque, lance d'abord `python train.py`.

## 2. Lance l'API

```powershell
uvicorn app.main:app --reload
```

Puis ouvre :
- `http://127.0.0.1:8000/health` — doit répondre `{"status": "ok", "model_loaded": true, ...}`
- `http://127.0.0.1:8000/docs` — documentation interactive, pour tester `/predict` à la main

## 3. Teste /predict avec un exemple

Dans `/docs`, clique sur `POST /predict` → « Try it out », et colle ce JSON (c'est la première ligne du dataset) :

```json
{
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
  "TotalCharges": 29.85
}
```

Réponse attendue : un JSON avec `churn` (true/false), `probability` (entre 0 et 1) et `model_version`.

## 4. Lance les tests

```powershell
pytest
```

Tu dois avoir 3 tests qui passent :
- `/health` répond 200
- `/predict` avec un client valide répond 200
- `/predict` avec un `tenure` négatif répond 422 (validation Pydantic)

## 5. Les points à retenir pour un entretien

- **Le modèle est chargé une seule fois au démarrage** (dans `lifespan`), pas à chaque requête. Sinon l'API serait lente.
- **Pydantic valide les entrées** : une valeur impossible (tenure négatif, contrat inconnu) est rejetée avec une erreur 422 claire, avant même d'appeler le modèle.
- **Le pipeline contient le prétraitement** : l'API envoie les données brutes au pipeline, exactement comme pendant l'entraînement. Pas de prétraitement refait à la main.
- **Si le modèle est absent, l'API répond 503** avec un message clair, au lieu de planter.

## 6. Si ça bloque

- `503 Modèle non chargé` : vérifie que `models/model.joblib` existe, puis relance `uvicorn`.
- `422` sur un client qui te semble valide : regarde le détail de l'erreur dans la réponse — c'est presque toujours une valeur exacte à corriger (`"No phone service"` et pas `"No"`, `"Fiber optic"` et pas `"Fibre"`, etc.).
- Les tests échouent avec une erreur de modèle : vérifie que tu lances `pytest` depuis la racine du dépôt, avec le venv activé.

## Prochaine étape

Étape 3 : tests et qualité — on a déjà 3 tests, on ajoutera la vérification du format et on nettoiera le code avant Docker.
