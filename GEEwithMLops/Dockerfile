FROM python:3.11-slim

WORKDIR /app

# Install basic system tools sometimes needed for specialized python libs
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONPATH=/app

# Copy requirements first to leverage Docker caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire project
COPY . .

# Ensure all expected data directories exist
RUN mkdir -p /app/data/raw /app/data/processed /app/data/models

EXPOSE 8000

CMD uvicorn src.fastapi:app --host 0.0.0.0 --port $PORT