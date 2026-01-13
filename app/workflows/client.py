# app/workflows/client.py

from functools import lru_cache

from agent_framework.azure import AzureOpenAIChatClient

from app.config import get_secrets


@lru_cache
def get_maf_client() -> AzureOpenAIChatClient:
    secrets = get_secrets()
    return AzureOpenAIChatClient(
        endpoint=str(secrets.AZURE_OPENAI_ENDPOINT),
        deployment_name=secrets.AZURE_OPENAI_RESPONSES_DEPLOYMENT_NAME.get_secret_value(),
        api_version=secrets.AZURE_OPENAI_API_VERSION.get_secret_value(),
        api_key=secrets.AZURE_OPENAI_API_KEY.get_secret_value(),
    )
