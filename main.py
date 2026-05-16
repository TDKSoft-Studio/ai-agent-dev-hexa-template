#!/usr/bin/env python3
"""
Point d'entrée de l'application.
Responsabilité : Initialisation et câblage de l'architecture hexagonale.
"""

import asyncio
from src.config.environment import EnvironmentConfig
from src.application.inspector_service import InspectorService
from src.adapters.inbound.cli_adapter import CliAdapter
# On suppose que SimpleAgent implémente l'interface/port de sortie LLM
from src.application.simple_agent import SimpleAgent 

async def main():
    print("\n" + "="*60)
    print("🚀 INITIALISATION DU SYSTÈME HEXAGONAL (SOLID)")
    print("="*60)

    try:
        # 1. Chargement de la configuration
        EnvironmentConfig.init()
        api_key = EnvironmentConfig.get_required("GROQ_API_KEY")
        print(f"✅ Configuration chargée (Clé API: {api_key[:15]}...)")

        # 2. Initialisation des Adaptateurs de Sortie (Driven Adapters)
        llm_adapter = SimpleAgent()  # Idéalement implémentant un Outbound Port

        # 3. Initialisation du Cœur Applicatif avec Injection de Dépendance
        # (L'application ne dépend que des abstractions)
        inspector_service = InspectorService(llm_port=llm_adapter)

        # 4. Initialisation de l'Adaptateur d'Entrée (Driver Adapter)
        cli = CliAdapter(agent_service=inspector_service)

        # 5. Exécution des tests de non-régression (Optionnel / découplé)
        print("\n📝 Exécution des tests de base...")
        test_response = await inspector_service.execute_query("Qu'est-ce que SOLID ?")
        print(f"🤖 Validation test: {test_response[:50]}...")

        # 6. Lancement du mode interactif
        await cli.run_interactive_mode()

    except ValueError as config_error:
        print(config_error)
    except Exception as e:
        print(f"\n❌ Erreur fatale lors de l'exécution: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())