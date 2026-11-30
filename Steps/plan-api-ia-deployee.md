# Plan détaillé — API IA déployée

**Objectif :** construire une API qui sert un vrai modèle d'IA, la tester, la conteneuriser et la déployer, pour prouver des compétences d'ingénieur IA.
**Point de départ :** bases en programmation et en data.
**Résultat final :** une API publique, un dépôt GitHub propre, un README qui raconte le projet, et une démo utilisable.

## Le projet choisi

**Modèle : prédiction de churn client (résiliation)**
- Dataset : Telco Customer Churn (Kaggle / open data, ~7 000 lignes, tabulaire).
- Tâche : classification binaire — le client va-t-il résilier, oui ou non ?
- Pourquoi ce choix : données tabulaires simples à comprendre, modèle rapide à entraîner, métriques claires, et cas d'usage très parlant en entreprise.

**Stack proposée**
- Python 3.11+, scikit-learn, pandas
- FastAPI + Pydantic (validation des entrées)
- pytest (tests)
- Docker
- GitHub + GitHub Actions (CI simple)
- Déploiement : Render ou Railway (offre gratuite pour démarrer)

---

## Étape 0 — Cadrage (environ 1 séance)

- Créer le dépôt GitHub `api-ia-churn` avec un README vide et une structure de dossiers.
- Écrire en 5 lignes : le problème, l'utilisateur de l'API, la métrique de succès.
- Définir la métrique principale : F1-score (le churn est déséquilibré, l'accuracy seule trompe).

**Livrable :** dépôt créé, README avec le cadrage.
**Réussi si :** quelqu'un qui lit le README comprend le projet en 30 secondes.

## Étape 1 — Données et modèle (environ 3-4 séances)

- Charger et explorer le dataset : valeurs manquantes, types, distribution de la cible.
- Nettoyer : encodage des catégories, gestion des manquants, split train / test (80/20, stratifié).
- Entraîner une baseline simple (régression logistique), puis un modèle plus fort (Random Forest ou Gradient Boosting).
- Comparer avec F1, précision, rappel et matrice de confusion. Choisir le meilleur modèle.
- Sauvegarder le modèle entraîné (`model.joblib`) et le pipeline de prétraitement avec lui — ne jamais refaire le prétraitement à la main dans l'API.
- Noter les résultats dans le README (métriques train / test).

**Livrable :** un notebook ou script `train.py` reproductible, modèle sauvegardé, métriques documentées.
**Réussi si :** on peut relancer l'entraînement d'une commande et retrouver les mêmes métriques.
**Piège à éviter :** fuite de données — le prétraitement (ex. encodage, scaling) doit être appris sur le train uniquement.

## Étape 2 — L'API FastAPI (environ 2-3 séances)

- Endpoint `GET /health` : retourne l'état de l'API et la version du modèle.
- Endpoint `POST /predict` : reçoit les caractéristiques d'un client, retourne la prédiction (churn oui/non), la probabilité, et la version du modèle.
- Valider les entrées avec Pydantic : types, valeurs autorisées, messages d'erreur clairs.
- Gérer les erreurs proprement : 422 pour une entrée invalide, 500 avec un message utile si le modèle échoue.
- Charger le modèle une seule fois au démarrage de l'API, pas à chaque requête.
- Ajouter la documentation automatique FastAPI (`/docs`) et tester chaque endpoint à la main.

**Livrable :** API qui tourne en local avec `uvicorn`, documentation interactive fonctionnelle.
**Réussi si :** un `curl` sur `/predict` retourne une prédiction cohérente en moins d'une seconde.

## Étape 3 — Tests et qualité (environ 1-2 séances)

- Tests unitaires : le prétraitement, le chargement du modèle.
- Tests d'API : `/health` répond 200, `/predict` répond 200 avec une entrée valide et 422 avec une entrée invalide.
- Lancer `pytest` et viser 100 % de tests qui passent avant de continuer.
- Ajouter un linter / formateur (ruff ou black) et un `.gitignore` propre.

**Livrable :** suite de tests qui passe, code formaté.
**Réussi si :** une modification cassée est détectée par les tests avant le déploiement.

## Étape 4 — Docker et CI (environ 1-2 séances)

- Écrire un `Dockerfile` : image Python slim, installation des dépendances, lancement d'uvicorn.
- Tester en local : `docker build` puis `docker run`, et vérifier `/health` et `/predict` dans le conteneur.
- Ajouter une GitHub Action simple : à chaque push, lancer les tests.
- Vérifier que l'image reste raisonnable en taille (pas de notebook ni de dataset brut dedans si inutile).

**Livrable :** image Docker qui tourne en local, CI verte sur GitHub.
**Réussi si :** quelqu'un peut cloner le dépôt, lancer Docker, et utiliser l'API sans installer Python.

## Étape 5 — Déploiement et suivi (environ 1 séance)

- Déployer sur Render ou Railway à partir du dépôt GitHub.
- Vérifier l'URL publique : `/health` et `/predict` fonctionnent depuis internet.
- Ajouter un logging simple : chaque prédiction logue la date, la version du modèle et le temps de réponse (sans données personnelles sensibles).
- Mettre l'URL publique et un exemple de requête `curl` dans le README.

**Livrable :** API publique fonctionnelle, URL dans le README.
**Réussi si :** un recruteur peut tester l'API depuis le README, sans t'écrire.

## Étape 6 — Portfolio (environ 1 séance)

- Finaliser le README : problème, données, modèle et métriques, architecture (schéma simple), comment lancer le projet, limites connues et prochaines améliorations.
- Ajouter une section « Ce que j'ai appris » : 3-4 points concrets (ex. éviter la fuite de données, valider avec Pydantic, charger le modèle au démarrage).
- Faire une dernière relecture du dépôt comme si tu étais recruteur : tout lien fonctionne, aucune clé secrète, aucune donnée personnelle.

**Livrable :** dépôt présentable, prêt à mettre dans un CV ou sur LinkedIn.
**Réussi si :** le projet raconte une histoire complète, de la donnée au déploiement.

---

## Rythme suggéré

Environ 3 à 4 semaines à raison de 3 à 5 heures par semaine. Ce rythme est une estimation, pas une contrainte : l'important est de terminer chaque étape avec son livrable avant de passer à la suivante.

## Checklist finale

- [ ] Modèle entraîné et métriques documentées
- [ ] `POST /predict` et `GET /health` fonctionnels
- [ ] Tests pytest qui passent
- [ ] Dockerfile testé en local
- [ ] CI GitHub verte
- [ ] API déployée et URL publique dans le README
- [ ] README complet et dépôt présentable

## Si tu bloques

- Modèle moins bon que la baseline : c'est normal, documente-le et explique pourquoi.
- Erreur Docker : vérifie d'abord que l'API tourne sans Docker, puis compare les deux environnements.
- Déploiement qui échoue : regarde les logs de la plateforme, 9 fois sur 10 c'est une variable d'environnement ou un port mal configuré.
