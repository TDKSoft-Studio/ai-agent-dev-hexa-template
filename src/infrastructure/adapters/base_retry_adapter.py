# src/infrastructure/adapters/base_retry_adapter.py
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import asyncio
from circuitbreaker import circuit

class ResilientGroqAdapter(GroqAdapterSimple):
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=10),
        retry=retry_if_exception_type((ConnectionError, TimeoutError))
    )
    @circuit(failure_threshold=5, recovery_timeout=60)
    async def generate(self, messages, temperature=0.7):
        return await super().generate(messages, temperature)
    
    async def generate_with_fallback(self, messages, **kwargs):
        try:
            return await self.generate(messages, **kwargs)
        except Exception as e:
            logger.critical("groq_circuit_open", fallback="using cached response")
            return "Service temporairement indisponible. Réessayez plus tard."
