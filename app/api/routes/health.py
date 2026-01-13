from enum import Enum

from fastapi import APIRouter, status
from pydantic import BaseModel, Field

from app.config import get_settings

settings = get_settings()
router = APIRouter()


class StatusEnum(str, Enum):
    OK = "OK"
    FAILURE = "FAILURE"
    CRITICAL = "CRITICAL"
    UNKNOWN = "UNKNOWN"


class HealthCheck(BaseModel):
    title: str = Field(..., description="API title")
    description: str = Field(..., description="API description")
    version: str = Field(..., description="API version")
    status: StatusEnum = Field(..., description="API current status")
    expire_time: int = Field(..., description="Token expire time in seconds")


@router.get(
    "/status",
    response_model=HealthCheck,
    status_code=status.HTTP_200_OK,
    tags=["Health Check"],
    summary="Performs health check",
    description="Performs health check and returns information about running service.",
)
def health_check():
    return HealthCheck(
        **{
            "title": settings.APP_TITLE,
            "description": settings.APP_DESCRIPTION,
            "version": settings.APP_VERSION,
            "status": StatusEnum.OK,
            "expire_time": settings.DEFAULT_EXPIRE_TIME,
        }
    )
