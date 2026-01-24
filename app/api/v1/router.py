from fastapi import APIRouter
from app.api.v1.routes import media, health

api_router = APIRouter()
api_router.include_router(health.router, prefix="", tags=["health"])
api_router.include_router(media.router, prefix="/media", tags=["media"])
