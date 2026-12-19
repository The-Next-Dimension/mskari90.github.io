from fastapi import APIRouter

from app.api.v1.routes import creative, health, items

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(creative.router, tags=["creative"])
api_router.include_router(items.router, prefix="/items", tags=["items"])
