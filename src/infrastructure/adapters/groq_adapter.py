import os
from typing import List, Optional, AsyncIterator
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_core.outputs import ChatGeneration

from src.domain.interfaces.llm_port import ILLMPort, Message, MessageRole, LLMResponse


class LangChainGroqAdapter(ILLMPort):
    """
    Adaptateur qui utilise langchain-groq comme couche d'infrastructure.
    On garde notre port hexagonale mais on utilise la puissance de LangChain.
    """
    
    def __init__(
        self, 
        api_key: Optional[str] = None, 
        model: str = "llama3-70b-8192",
        temperature: float = 0.7
    ):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY non trouvée dans .env")
        
        self.model = model
        self.temperature = temperature
        
        # Le vrai client LangChain
        self.llm = ChatGroq(
            api_key=self.api_key,
            model=model,
            temperature=temperature,
            timeout=60,
            max_retries=2
        )
    
    def _convert_to_langchain(self, messages: List[Message]) -> List:
        """Convertit nos messages métier vers le format LangChain"""
        langchain_messages = []
        
        for msg in messages:
            if msg.role == MessageRole.SYSTEM:
                langchain_messages.append(SystemMessage(content=msg.content))
            elif msg.role == MessageRole.USER:
                langchain_messages.append(HumanMessage(content=msg.content))
            elif msg.role == MessageRole.ASSISTANT:
                langchain_messages.append(AIMessage(content=msg.content))
        
        return langchain_messages
    
    def _convert_from_langchain(self, response: ChatGeneration) -> LLMResponse:
        """Convertit la réponse LangChain vers notre format"""
        return LLMResponse(
            content=response.text,
            model=self.model,
            usage={
                "prompt_tokens": getattr(response.generation_info, 'prompt_tokens', 0) if response.generation_info else 0,
                "completion_tokens": getattr(response.generation_info, 'completion_tokens', 0) if response.generation_info else 0,
                "total_tokens": getattr(response.generation_info, 'total_tokens', 0) if response.generation_info else 0
            },
            finish_reason="stop"
        )
    
    async def generate(
        self,
        messages: List[Message],
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> LLMResponse:
        """Génération async avec LangChain"""
        
        # Conversion des messages
        langchain_messages = self._convert_to_langchain(messages)
        
        # Configuration du modèle pour cet appel
        llm_with_config = self.llm.bind(temperature=temperature)
        if max_tokens:
            llm_with_config = llm_with_config.bind(max_tokens=max_tokens)
        
        # Appel asynchrone
        response = await llm_with_config.ainvoke(langchain_messages, **kwargs)
        
        return LLMResponse(
            content=response.content,
            model=self.model,
            usage={},  # LangChain ne donne pas facilement les tokens, à enrichir
            finish_reason="stop"
        )
    
    async def stream_generate(
        self,
        messages: List[Message],
        temperature: float = 0.7,
        **kwargs
    ) -> AsyncIterator[str]:
        """Streaming avec LangChain"""
        
        langchain_messages = self._convert_to_langchain(messages)
        
        llm_with_config = self.llm.bind(temperature=temperature)
        
        async for chunk in llm_with_config.astream(langchain_messages, **kwargs):
            if chunk.content:
                yield chunk.content
    
    async def get_available_models(self) -> List[str]:
        """Modèles disponibles via Groq"""
        return [
            "llama3-70b-8192",
            "llama3-8b-8192", 
            "mixtral-8x7b-32768",
            "gemma2-9b-it",
            "llama-3.1-70b-versatile",
            "llama-3.1-8b-instant"
        ]
    
    def __repr__(self) -> str:
        return f"LangChainGroqAdapter(model={self.model})"