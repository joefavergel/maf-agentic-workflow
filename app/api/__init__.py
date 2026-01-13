from fastapi import APIRouter

from app.api.routes import health, documents, executions

api_router = APIRouter()

api_router.include_router(health.router)
api_router.include_router(documents.router, tags=["Documents"])
api_router.include_router(executions.router, tags=["Executions"])
