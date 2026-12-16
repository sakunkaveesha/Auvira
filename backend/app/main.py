"""Auvira backend - FastAPI entry point.

Step 0 (skeleton): the endpoints return mock data so the Flutter app can be
built and connected before the real AI models are ready.

Run locally:   uvicorn app.main:app --reload
API docs:      http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI

from app.config import settings
from app.routers import feedback, mood, playlist

API_PREFIX = "/api/v1"

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description="Mood analysis and context-aware playlist API for the Auvira app.",
)

app.include_router(mood.router, prefix=API_PREFIX)
app.include_router(playlist.router, prefix=API_PREFIX)
app.include_router(feedback.router, prefix=API_PREFIX)


@app.get("/health", tags=["system"])
def health() -> dict:
    """Quick check that the server is running."""
    return {"status": "ok", "version": settings.version, "mode": settings.mode}
