# src/shared/logging_config.py
import structlog
from structlog.processors import JSONRenderer, TimeStamper

structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        TimeStamper(fmt="iso"),
        JSONRenderer()
    ]
)

logger = structlog.get_logger()

# Dans l'adaptateur
logger.info("groq_request", 
            model=self.model, 
            message_count=len(messages),
            temperature=temperature)

try:
    response = await self.client.chat.completions.create(...)
    logger.info("groq_response", 
                tokens=response.usage.total_tokens,
                latency_ms=latency)
except Exception as e:
    logger.error("groq_error", 
                 error_type=type(e).__name__, 
                 model=self.model)
    raise