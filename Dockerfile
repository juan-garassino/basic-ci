FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir fastapi uvicorn

COPY api api

# Cloud Run tells the container which port to listen on
CMD uvicorn api.fast:app --host 0.0.0.0 --port ${PORT:-8080}
