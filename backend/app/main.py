from fastapi import FastAPI

from app.api.v1.endpoints import health, services

app = FastAPI(
    title="CloudOps AI",
    description=(
        "AI-Driven Cloud Infrastructure Monitoring & Intelligent Incident Detection"
    ),
    version="0.1.0",
)

app.include_router(health.router)
app.include_router(services.router)
