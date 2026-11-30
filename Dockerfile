# syntax=docker/dockerfile:1
FROM python:3.12-slim

WORKDIR /app

# Dépendances d'abord : le cache Docker est réutilisé tant que requirements.txt ne change pas.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Code de l'API et modèle entraîné.
COPY app/ ./app/
COPY models/ ./models/

EXPOSE 8001

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
