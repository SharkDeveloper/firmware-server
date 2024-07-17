from fastapi import APIRouter

from .endpoints import router

firmwares_router = APIRouter()
firmwares_router.include_router(router)
