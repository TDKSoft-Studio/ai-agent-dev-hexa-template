from src.domain.ports.inbound.agent_use_case import AgentUseCase

class InspectorService(AgentUseCase):
    """Cœur de l'application orchestrant la logique d'inspection"""
    def __init__(self, llm_port, db_port=None):
        self._llm_port = llm_port
        self._db_port = db_port  # Prêt à recevoir votre adaptateur MariaDB

    async def execute_query(self, user_query: str) -> str:
        # Logique métier : analyser la requête, décider d'appeler la DB ou non via les ports
        # Pour l'instant, simule l'appel au LLM
        return await self._llm_port.chat(user_query)