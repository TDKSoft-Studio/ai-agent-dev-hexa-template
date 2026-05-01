import os
from typing import Optional
from enum import Enum

from src.domain.interfaces.llm_port import ILLMPort
# from src.infrastructure.adapters.langchain_groq_adapter import LangChainGroqAdapter
from src.infrastructure.adapters.groq_adapter_simple import GroqAdapterSimple


class LLMProvider(Enum):
    GROQ = "groq"
    OLLAMA = "ollama"  # Pour plus tard


class LLMFactory:
    """Factory SOLID pour créer nos adaptateurs"""
    
    _instances = {}
    
    @classmethod
    def create(cls, provider: Optional[LLMProvider] = None) -> ILLMPort:
        if provider is None:
            provider_name = os.getenv("LLM_PROVIDER", "groq").lower()
            try:
                provider = LLMProvider(provider_name)
            except ValueError:
                raise ValueError(f"Provider inconnu: {provider_name}")
        
        # Cache pattern
        if provider.value in cls._instances:
            return cls._instances[provider.value]
        
        if provider == LLMProvider.GROQ:
            adapter = LangChainGroqAdapter(
                api_key=os.getenv("GROQ_API_KEY"),
                model=os.getenv("GROQ_MODEL", "llama3-70b-8192"),
                temperature=float(os.getenv("LLM_TEMPERATURE", "0.7"))
            )
        else:
            raise NotImplementedError(f"Provider {provider} non implémenté")
        
        cls._instances[provider.value] = adapter
        return adapter
    
    @classmethod
    def clear_cache(cls):
        cls._instances.clear()


def get_llm() -> ILLMPort:
    """Helper pour récupérer l'instance LLM configurée"""
    return LLMFactory.create()