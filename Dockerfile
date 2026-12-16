# 1. Start from an official, lightweight Python base image
FROM python:3.13-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy and install dependencies first (Docker caches this layer unless requirements.txt changes)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy application code and sample data into the container
COPY src/ ./src/
COPY data/ ./data/

# 5. GCP Cloud Run injects $PORT (defaults to 8080) and expects the app to listen on 0.0.0.0
ENV PORT=8080
EXPOSE 8080

CMD ["sh", "-c", "uvicorn src.main:app --host 0.0.0.0 --port ${PORT}"]
