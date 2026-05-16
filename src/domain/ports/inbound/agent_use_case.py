from abc import ABC, abstractmethod

class AgentUseCase(ABC):
    @abstractmethod
    async def execute_query(self, user_query: str) -> str:
        """Exécute une requête utilisateur (mélange de chat et d'inspection SQL)"""
        pass