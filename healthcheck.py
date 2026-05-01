# healthcheck.py
import asyncio
import sys
from src.infrastructure.config.llm_factory import get_llm

async def healthcheck():
    try:
        llm = get_llm()
        # Test réel de l'API
        response = await llm.generate_simple("Health check - respond with 'OK' only")
        if "OK" in response:
            print("✅ Healthcheck OK")
            sys.exit(0)
        else:
            print(f"❌ Healthcheck failed: unexpected response {response}")
            sys.exit(1)
    except Exception as e:
        print(f"❌ Healthcheck failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(healthcheck())
