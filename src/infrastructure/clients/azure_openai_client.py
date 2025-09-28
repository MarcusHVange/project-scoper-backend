from openai import AzureOpenAI
from src.core.clients.abs_ai_client import AbsAIClient
from src.infrastructure.config.app_config import AppConfig

class AzureOpenAIClient(AbsAIClient):
    def __init__(self, app_config: AppConfig) -> None:
        self.azure_openai_key = app_config.AZURE_OPENAI_KEY
        self.azure_openai_endpoint = app_config.AZURE_OPENAI_ENDPOINT
        self.azure_openai_version = app_config.AZURE_OPENAI_VERSION
        self.azure_openai_deployment = app_config.AZURE_OPENAI_DEPLOYMENT

        # Create openai client
        self.openai_client = AzureOpenAI(
            api_key=self.azure_openai_key,
            api_version=self.azure_openai_version,
            azure_endpoint=self.azure_openai_endpoint,
        )

    def add_messages(self, messages):
        return self.openai_client.chat.completions.create(
            model=self.azure_openai_deployment, messages=messages
        )

    def get_message_content(self, response):
        return response.choices[0].message.content