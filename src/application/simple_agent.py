"""Service agent simplifié pour validation locale"""

import os
from typing import List, Dict, AsyncIterator, Optional
from dotenv import load_dotenv
from src.infrastructure.adapters.groq_adapter_simple import GroqAdapterSimple

# Charge .env
load_dotenv()


class SimpleAgent:
    """
    Agent IA simplifié avec historique de conversation
    Architecture hexagonale version minimaliste
    """

    def __init__(self, model: Optional[str] = None):
        # Force la lecture depuis .env si model n'est pas spécifié
        if model is None:
            model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
        
        print(f"🔧 Initialisation avec le modèle: {model}")
        self.llm = GroqAdapterSimple(model=model)
        self.history: List[Dict[str, str]] = []
        self.current_model = model

    def clear_history(self):
        """Efface l'historique de conversation"""
        self.history = []

    async def chat(self, user_message: str) -> str:
        """
        Envoie un message et reçoit une réponse
        Maintient l'historique automatiquement
        """
        # Ajout du message utilisateur à l'historique
        self.history.append({"role": "user", "content": user_message})

        # Génération de la réponse
        response = await self.llm.generate(self.history)

        # Ajout de la réponse à l'historique
        self.history.append({"role": "assistant", "content": response})

        return response

    async def chat_stream(self, user_message: str) -> AsyncIterator[str]:
        """
        Version streaming du chat
        """
        self.history.append({"role": "user", "content": user_message})

        full_response = ""
        async for chunk in self.llm.stream_generate(self.history):
            full_response += chunk
            yield chunk

        self.history.append({"role": "assistant", "content": full_response})

    async def get_models(self) -> List[str]:
        """Récupère la liste des modèles disponibles"""
        return [
            "llama3-70b-8192",
            "llama3-8b-8192",
            "mixtral-8x7b-32768",
            "llama-3.1-70b-versatile"
        ]