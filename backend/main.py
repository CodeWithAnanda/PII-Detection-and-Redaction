
from fastapi import FastAPI
from app.routes import health

app = FastAPI(
    title="PII Detection and Redaction API",
    description="API for detecting and redacting Personally Identifiable Information.",
    version="1.0.0"
)

app.include_router(health.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to PII Detection and Redaction API",
        "status": "running"
    }
