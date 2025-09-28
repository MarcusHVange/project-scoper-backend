
from fastapi import Depends
from src.infrastructure.clients.azure_openai_client import AzureOpenAIClient
from src.infrastructure.services.scoping_service import ScopingService
from src.infrastructure.config.app_config import AppConfig
from src.core.clients.abs_ai_client import AbsAIClient

def get_app_config():
    return AppConfig()

def get_llm_client(app_config: AppConfig = Depends(get_app_config)):
    return AzureOpenAIClient(app_config)

def get_scoping_service(llm_client: AbsAIClient = Depends(get_llm_client)):
    return ScopingService(llm_client)