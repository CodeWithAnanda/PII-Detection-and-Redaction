
from fastapi import FastAPI

app = FastAPI(
    title="PII Detection and Redaction API",
    description="API for detecting and redacting Personally Identifiable Information.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to PII Detection and Redaction API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "PII Detection and Redaction API"
    }
