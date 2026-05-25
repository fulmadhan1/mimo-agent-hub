import pytest
from mimo_agent_hub.main import ReviewAgent, TestGenerator, DocsAgent, RefactorAgent

@pytest.mark.asyncio
async def test_review_agent():
    agent = ReviewAgent()
    result = await agent.analyze("def foo(): pass", {})
    assert "findings" in result

@pytest.mark.asyncio
async def test_test_generator():
    agent = TestGenerator()
    result = await agent.analyze("def foo(): pass", {})
    assert "tests" in result
