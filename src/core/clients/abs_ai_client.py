from abc import ABC, abstractmethod
from src.core.schemas.llm_client import Message

class AbsAIClient(ABC):
    @abstractmethod
    def add_messages(self, messages: list[Message]) -> list:
        """
        Sends messages to the AI client and returns the response.
        """
        pass

    @abstractmethod
    def get_message_content(self, response) -> str:
        """
        Extracts and returns the content from the AI client's response.
        """
        pass