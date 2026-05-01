"""Adaptateur Groq ultra-simplifié pour validation locale"""

import os
from typing import List, Dict, Optional, AsyncIterator

try:
    from groq import AsyncGroq
except ImportError:
    raise ImportError("Installez groq: pip install groq")


class GroqAdapterSimple:
    """Version simplifiée de l'adaptateur Groq"""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "llama-3.1-8b-instant"):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError(
                "GROQ_API_KEY non trouvée!\n"
                "Créez un fichier .env avec: GROQ_API_KEY=votre_clé"
            )
        
        self.client = AsyncGroq(api_key=self.api_key)
        self.model = model
    
    async def generate_simple(self, prompt: str) -> str:
        """Génération ultra-simple"""
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content
    
    async def generate(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7
    ) -> str:
        """Génération avec historique"""
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature
        )
        return response.choices[0].message.content
    
    async def stream_generate(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7
    ) -> AsyncIterator[str]:
        """Streaming"""
        stream = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            stream=True
        )
        
        async for chunk in stream:
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
