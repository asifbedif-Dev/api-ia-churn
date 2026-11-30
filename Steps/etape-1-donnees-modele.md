# Étape 1 — Données et modèle

## Ce que tu vas faire

1. Explorer le dataset Telco Churn.
2. Entraîner une baseline (régression logistique), puis un Random Forest.
3. Comparer avec le F1-score, pas seulement l'accuracy.
4. Sauvegarder le meilleur modèle dans `models/model.joblib`.

## 1. Mets le fichier train.py dans ton dépôt

Le fichier `train.py` joint est complet. Copie-le à la racine de ton dépôt `api-ia-churn`, à côté de `app/`, `data/` et `tests/`.

Vérifie que le CSV est bien ici :

```text
data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv
```

## 2. Explore rapidement les données (optionnel mais utile)

Avant de lancer l'entraînement, regarde les données :

```powershell
python -c "import pandas as pd; df = pd.read_csv('data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv'); print(df.shape); print(df['Churn'].value_counts(normalize=True)); print(df.isna().sum().sum())"
```

Ce que tu dois voir :
- 7 043 lignes, 21 colonnes
- environ 26-27 % de churn (`Yes`)
- quelques valeurs manquantes dans `TotalCharges` (des espaces vides) — le script les gère

## 3. Lance l'entraînement

```powershell
python train.py
```

Le script affiche pour chaque modèle : F1-score, matrice de confusion et rapport de classification, puis sauvegarde le meilleur modèle.

## 4. Ce qu'il faut vérifier

- Le F1-score des deux modèles est du même ordre de grandeur (souvent autour de 0,55 à 0,65 sur ce dataset — ne cherche pas 0,90, ce n'est pas réaliste ici).
- Le Random Forest fait en général un peu mieux que la baseline, mais ce n'est pas garanti.
- Le fichier `models/model.joblib` existe après l'exécution.
- Aucune fuite de données : le prétraitement est dans le `Pipeline`, donc appris sur le train uniquement.

## 5. Les points à retenir pour un entretien

- **Pourquoi le F1 et pas l'accuracy ?** Parce que seulement ~27 % des clients résilient. Un modèle qui prédit toujours « pas de churn » aurait ~73 % d'accuracy et serait inutile.
- **Pourquoi `class_weight="balanced"` ?** Pour donner plus de poids à la classe minoritaire (les churners).
- **Pourquoi sauvegarder le pipeline entier ?** Parce que l'API doit appliquer exactement le même prétraitement que l'entraînement. Si tu sauvegardes le modèle seul, l'API devra refaire l'encodage à la main — et elle se trompera.

## 6. Si ça bloque

- `FileNotFoundError` : vérifie le nom exact du CSV et le chemin `data/raw/`.
- `ModuleNotFoundError: sklearn` : vérifie que le venv est activé et que `pip install -r requirements.txt` a bien été fait.
- Temps d'entraînement long : c'est normal pour le Random Forest (200 arbres), laisse-le tourner une minute ou deux.

## Prochaine étape

Étape 2 : brancher ce modèle dans l'API FastAPI — charger `models/model.joblib` au démarrage, valider l'entrée avec Pydantic, et exposer `POST /predict`.
