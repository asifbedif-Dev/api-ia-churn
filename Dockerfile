# syntax=docker/dockerfile:1
FROM python:3.12-slim

WORKDIR /app

# Dépendances d'abord : le cache Docker est réutilisé tant que requirements.txt ne change pas.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Code de l'API et modèle entraîné.
COPY app/ ./app/
COPY models/ ./models/

EXPOSE 8085

# Render (et la plupart des plateformes) impose le port via la variable $PORT.
# En local, $PORT n'existe pas : on retombe sur 8000.
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8085}"]
