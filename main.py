#!/usr/bin/env python3
"""Test rapide pour valider l'architecture"""

import asyncio
import os
import sys

# Ajout du chemin pour les imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Chargement des variables d'environnement
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("Installation de python-dotenv...")
    os.system("pip install python-dotenv")
    from dotenv import load_dotenv
    load_dotenv()


from src.application.simple_agent import SimpleAgent


async def main():
    print("\n" + "="*60)
    print("🚀 TEST DE L'ARCHITECTURE HEXAGONALE")
    print("="*60)
    
    # Vérification de la clé API
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("\n❌ GROQ_API_KEY non trouvée!")
        print("\nCréez un fichier .env avec:")
        print("  GROQ_API_KEY=votre_clé_groq")
        print("\nObtenez votre clé: https://console.groq.com")
        return
    
    print(f"✅ Clé API trouvée: {api_key[:15]}...")
    
    try:
        # Création de l'agent
        print("\n📝 Initialisation de l'agent...")
        agent = SimpleAgent()
        
        # Test 1: Question simple
        print("\n📝 Test 1: Question simple")
        print("-" * 40)
        response = await agent.chat("Qu'est-ce que l'architecture hexagonale en une phrase ?")
        print(f"🤖 Réponse: {response}")
        
        # Test 2: Question avec contexte
        print("\n📝 Test 2: Mémoire de conversation")
        print("-" * 40)
        response = await agent.chat("Quel langage de programmation est le plus adapté pour cette architecture ?")
        print(f"🤖 Réponse: {response}")
        
        print("\n" + "="*60)
        print("✅ TESTS RÉUSSIS ! L'architecture fonctionne.")
        print("="*60)
        
        # Option interactive
        print("\n💬 Voulez-vous discuter avec l'agent? (o/n)")
        choix = input("👉 Votre choix: ").strip().lower()
        
        if choix in ['o', 'oui', 'y', 'yes']:
            print("\n" + "="*60)
            print("🤖 MODE INTERACTIF - Tapez 'quit' pour quitter")
            print("="*60)
            
            while True:
                user_input = input("\n🧑 Vous: ").strip()
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("👋 Au revoir!")
                    break
                if user_input:
                    response = await agent.chat(user_input)
                    print(f"🤖 Agent: {response}")
        
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())