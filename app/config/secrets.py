from functools import lru_cache

from pydantic import Field, SecretStr, HttpUrl
from pydantic_settings import BaseSettings


class Secrets(BaseSettings):
    AZURE_OPENAI_ENDPOINT: HttpUrl = Field(...)
    AZURE_OPENAI_RESPONSES_DEPLOYMENT_NAME: SecretStr = Field(...)
    AZURE_OPENAI_API_VERSION: SecretStr = Field(...)
    AZURE_OPENAI_API_KEY: SecretStr = Field(...)


@lru_cache()
def get_secrets() -> Secrets:
    return Secrets()
