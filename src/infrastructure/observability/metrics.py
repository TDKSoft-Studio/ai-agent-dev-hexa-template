# src/infrastructure/observability/metrics.py
from prometheus_client import Counter, Histogram, Gauge

llm_requests = Counter('llm_requests_total', 'Total LLM requests', ['provider', 'model'])
llm_latency = Histogram('llm_request_duration_seconds', 'LLM request latency', ['provider'])
llm_tokens = Counter('llm_tokens_total', 'Tokens consumed', ['type'])  # prompt/completion
active_sessions = Gauge('active_sessions', 'Current active agent sessions')

# Middleware
async def track_metrics(func):
    async def wrapper(*args, **kwargs):
        start = time.time()
        llm_requests.labels(provider='groq', model=self.model).inc()
        active_sessions.inc()
        try:
            result = await func(*args, **kwargs)
            llm_latency.labels(provider='groq').observe(time.time() - start)
            return result
        finally:
            active_sessions.dec()
    return wrapper
