import pytest
from unittest.mock import Mock, AsyncMock
from agent.agent import build_agent

# Mock the Foundry client
def mock_foundry_client():
    mock_client = Mock()
    mock_client.chat = AsyncMock(return_value=Mock(output="Mocked response", usage=100, artifacts={}))
    return mock_client

def test_agent_build():
    # Test agent creation with mocked client
    mock_client = mock_foundry_client()
    agent = build_agent(
        endpoint="http://mock",
        api_key="mock",
        model="gpt-4",
        project_id="mock",
        tool_registry={}
    )
    assert agent is not None
    # Test the agent run method would require more mocking
    # For now, check the structure is correct

# Add async tests later with proper mocking
