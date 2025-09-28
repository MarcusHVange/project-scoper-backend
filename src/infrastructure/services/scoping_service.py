from src.core.services.abs_scoping_service import AbsScopingService
from src.core.clients.abs_ai_client import AbsAIClient

class ScopingService(AbsScopingService):
    def __init__(self, llm_client: AbsAIClient):
        self.llm_client = llm_client

    def get_llm_response(self, query: str) -> str:
        response = self.llm_client.add_messages([{"role": "user", "content": query}])
        return self.llm_client.get_message_content(response)