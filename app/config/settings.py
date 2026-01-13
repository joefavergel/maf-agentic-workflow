from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    ENVIRONMENT: str = Field(...)
    APP_TITLE: str = Field(...)
    APP_DESCRIPTION: str = Field(...)
    APP_VERSION: str = Field(...)
    DEFAULT_EXPIRE_TIME: int = Field(...)


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings: Settings = get_settings()
