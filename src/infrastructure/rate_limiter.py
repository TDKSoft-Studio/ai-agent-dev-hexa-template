# src/infrastructure/rate_limiter.py
from asyncio import Semaphore
from collections import deque
import time

class SlidingWindowRateLimiter:
    def __init__(self, max_requests: int = 30, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = deque()
        self.lock = asyncio.Lock()
    
    async def acquire(self):
        async with self.lock:
            now = time.time()
            # Clean old requests
            while self.requests and self.requests[0] < now - self.window_seconds:
                self.requests.popleft()
            
            if len(self.requests) >= self.max_requests:
                wait_time = self.window_seconds - (now - self.requests[0])
                await asyncio.sleep(wait_time)
                return await self.acquire()
            
            self.requests.append(now)
            return True

# Intégration dans l'adaptateur
class RateLimitedGroqAdapter(GroqAdapterSimple):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.rate_limiter = SlidingWindowRateLimiter(max_requests=30)
    
    async def generate(self, messages, temperature=0.7):
        await self.rate_limiter.acquire()
        return await super().generate(messages, temperature)
