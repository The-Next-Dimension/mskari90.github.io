from fastapi import FastAPI
from app.api.v1.router import api_router
from app.config import settings

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Starter API for The Next Dimension Studios.",
    debug=settings.debug,
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def root() -> dict[str, str]:
    return {
        "app": settings.app_name,
        "status": "running",
        "environment": settings.environment,
    }
