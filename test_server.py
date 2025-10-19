"""
Example test file for the MCP server.
Run with: uv run pytest test_server.py
"""

import pytest
from server import mcp


@pytest.mark.asyncio
async def test_get_greeting_default():
    """Test greeting with default name."""
    result = await mcp._tool_manager._tools["get_greeting"].fn()
    assert "Hello, World!" in result
    assert "FastMCP" in result


@pytest.mark.asyncio
async def test_get_greeting_custom():
    """Test greeting with custom name."""
    result = await mcp._tool_manager._tools["get_greeting"].fn(name="Alice")
    assert "Hello, Alice!" in result


@pytest.mark.asyncio
async def test_calculate_sum():
    """Test sum calculation."""
    result = await mcp._tool_manager._tools["calculate_sum"].fn(numbers=[1, 2, 3, 4, 5])
    assert result["sum"] == 15
    assert result["count"] == 5
    assert result["average"] == 3.0


@pytest.mark.asyncio
async def test_calculate_sum_empty():
    """Test sum calculation with empty list."""
    result = await mcp._tool_manager._tools["calculate_sum"].fn(numbers=[])
    assert result["sum"] == 0
    assert result["count"] == 0
    assert "error" in result


@pytest.mark.asyncio
async def test_analyze_text():
    """Test text analysis."""
    text = "Hello world\nThis is a test"
    result = await mcp._tool_manager._tools["analyze_text"].fn(text=text)
    assert result["words"] == 5
    assert result["lines"] == 2
    assert result["characters"] > 0


@pytest.mark.asyncio
async def test_server_info_resource():
    """Test server info resource."""
    result = await mcp._resource_manager._resources["info://server/info"].fn()
    assert "Example MCP Server" in result
    assert "version" in result


@pytest.mark.asyncio
async def test_code_review_prompt():
    """Test code review prompt generation."""
    result = await mcp._prompt_manager._prompts["code_review_prompt"].fn(
        language="python"
    )
    assert "python" in result.lower()
    assert "review" in result.lower()
