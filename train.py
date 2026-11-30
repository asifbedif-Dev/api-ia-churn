
"""Étape 1 — Données et modèle : prédiction de churn Telco.

# 1. charger data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv
# 2. nettoyer, split train/test stratifié
# 3. entraîner baseline puis Random Forest / Gradient Boosting
# 4. évaluer avec le F1-score
# 5. sauvegarder le pipeline dans models/model.joblib


Usage (depuis la racine du dépôt, venv activé) :
    python train.py

Entrée : data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv
Sortie : models/model.joblib (pipeline complet : prétraitement + modèle)
"""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_PATH = Path("data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv")
MODEL_PATH = Path("models/model.joblib")
RANDOM_STATE = 42


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)

    # TotalCharges est lu comme texte à cause d'espaces vides : on le convertit.
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

    # customerID n'apporte aucun signal : on le retire.
    df = df.drop(columns=["customerID"])

    # Cible : Yes -> 1, No -> 0
    df["Churn"] = (df["Churn"] == "Yes").astype(int)

    return df


def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    numeric_features = X.select_dtypes(include="number").columns.tolist()
    categorical_features = X.select_dtypes(exclude="number").columns.tolist()

    numeric = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    categorical = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
    return ColumnTransformer(
        transformers=[
            ("num", numeric, numeric_features),
            ("cat", categorical, categorical_features),
        ]
    )


def evaluate(name: str, y_true, y_pred) -> float:
    f1 = f1_score(y_true, y_pred)
    print(f"\n=== {name} ===")
    print(f"F1-score : {f1:.3f}")
    print("Matrice de confusion :")
    print(confusion_matrix(y_true, y_pred))
    print(classification_report(y_true, y_pred, digits=3))
    return f1


def main() -> None:
    df = load_data()
    print(f"Dataset : {df.shape[0]} lignes, {df.shape[1]} colonnes")
    print(f"Taux de churn : {df['Churn'].mean():.1%}")
    print(f"Valeurs manquantes après conversion : {int(df.isna().sum().sum())}")

    X = df.drop(columns=["Churn"])
    y = df["Churn"]

    # Split stratifié : même proportion de churn dans train et test.
    # Le prétraitement est appris sur le train uniquement, via le Pipeline.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y
    )
    print(f"Train : {len(X_train)} lignes | Test : {len(X_test)} lignes")

    preprocessor = build_preprocessor(X_train)

    models = {
        "Baseline — Régression logistique": LogisticRegression(
            max_iter=1000, class_weight="balanced", random_state=RANDOM_STATE
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=200, random_state=RANDOM_STATE,
            class_weight="balanced", n_jobs=-1,
        ),
    }

    best_name, best_f1, best_pipeline = None, -1.0, None
    for name, model in models.items():
        pipeline = Pipeline(
            steps=[("preprocessor", preprocessor), ("model", model)]
        )
        pipeline.fit(X_train, y_train)
        f1 = evaluate(name, y_test, pipeline.predict(X_test))
        if f1 > best_f1:
            best_name, best_f1, best_pipeline = name, f1, pipeline

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_pipeline, MODEL_PATH)
    print(f"\nMeilleur modèle : {best_name} (F1 = {best_f1:.3f})")
    print(f"Modèle sauvegardé : {MODEL_PATH}")


if __name__ == "__main__":
    main()
