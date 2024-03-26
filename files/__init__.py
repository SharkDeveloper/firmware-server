from fastapi import APIRouter

from .endpoints import router

files_router = APIRouter()
files_router.include_router(router)
