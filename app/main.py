# FastAPI application entry point.
from fastapi import FastAPI

from app.routers import auth

app = FastAPI(title="Test-deployment", version="0.1.0")

API_PREFIX = "/api/v1"

app.include_router(auth.router, prefix=API_PREFIX)


@app.get("/health")
async def health_check() -> dict:
    return {"status": "ok"}


@app.get("/ping")
async def ping() -> str:
    return "PONG"
