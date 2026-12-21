"""Agregator router API v1."""

from fastapi import APIRouter

from app.api.v1.endpoints import admin, ai, aksara, auth, kawruh, learning, macapat, paribasan, sanskrit, users

api_router = APIRouter()
api_router.include_router(aksara.router, prefix="/aksara", tags=["aksara"])
api_router.include_router(kawruh.router, prefix="/kawruh", tags=["kawruh"])
api_router.include_router(paribasan.router, prefix="/paribasan", tags=["paribasan"])
api_router.include_router(sanskrit.router, prefix="/sanskerta", tags=["sanskerta"])
api_router.include_router(macapat.router, prefix="/macapat", tags=["macapat"])
api_router.include_router(ai.router, prefix="/ai", tags=["ai"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
api_router.include_router(learning.router, prefix="/learning", tags=["learning"])
api_router.include_router(auth.router)
api_router.include_router(auth.router, prefix="/admin")
api_router.include_router(users.router)
