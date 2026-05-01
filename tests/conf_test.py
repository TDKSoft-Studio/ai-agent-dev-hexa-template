# tests/conftest.py
import pytest
from unittest.mock import AsyncMock, MagicMock
from src.domain.interfaces.llm_port import ILLMPort
from src.application.simple_agent import SimpleAgent

@pytest.fixture
def mock_llm_port():
    mock = AsyncMock(spec=ILLMPort)
    mock.generate.return_value = MagicMock(content="Mock response", model="test", usage={})
    return mock

@pytest.fixture
def agent(mock_llm_port):
    return SimpleAgent(llm_port=mock_llm_port)

# tests/unit/test_agent.py
@pytest.mark.asyncio
async def test_chat_adds_to_history(agent):
    response = await agent.chat("Hello")
    assert len(agent.history) == 2
    assert agent.history[0]["role"] == "user"
    assert agent.history[1]["role"] == "assistant"

# tests/integration/test_groq_real.py
@pytest.mark.asyncio
async def test_groq_real_connection():
    adapter = GroqAdapterSimple()
    response = await adapter.generate_simple("Say 'OK'")
    assert "OK" in response