import sys
from src.domain.ports.inbound.agent_use_case import AgentUseCase

class CliAdapter:
    """Adaptateur d'entrée pour l'interface en ligne de commande (CLI)"""
    def __init__(self, agent_service: AgentUseCase):
        self._agent_service = agent_service

    async def run_interactive_mode(self):
        print("\n" + "="*60)
        print("🤖 MODE INTERACTIF - TAPEZ 'quit' POUR QUITTER")
        print("="*60)
        
        while True:
            try:
                user_input = input("\n🧑 Vous: ").strip()
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("👋 Au revoir!")
                    sys.exit(0)
                if user_input:
                    response = await self._agent_service.execute_query(user_input)
                    print(f"🤖 Agent: {response}")
            except (KeyboardInterrupt, SystemExit):
                print("\n👋 Au revoir!")
                break