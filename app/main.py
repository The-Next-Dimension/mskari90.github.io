from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.config import settings

app = FastAPI(
    title=settings.app_name,
    version="0.2.0",
    description="AI-assisted creative studio API for The Next Dimension.",
    debug=settings.debug,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://the-next-dimension.github.io",
        "https://the-next-dimension.github.io/mskari90.github.io",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def root() -> dict[str, str]:
    return {
        "app": settings.app_name,
        "status": "running",
        "environment": settings.environment,
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "the-next-dimension-api"}
