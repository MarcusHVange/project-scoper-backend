from abc import ABC, abstractmethod

class AbsScopingService(ABC):
    @abstractmethod
    def get_llm_response(self, query: str) -> str:
        """
        Interacts with the LLM to get a response based on the provided query.
        """
        pass