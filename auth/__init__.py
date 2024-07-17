from fastapi import APIRouter
from .endpoints import router

auth_router = APIRouter()

auth_router.include_router(router)
