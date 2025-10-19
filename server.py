from mcp.server.fastmcp import FastMCP
import asyncio
from typing import Dict, Any, List, Optional
from pathlib import Path
import json

# Create an MCP server with a descriptive name
mcp = FastMCP("Example MCP Server")

# ============================================================================
# TOOLS - Functions that can be called by the LLM
# ============================================================================


@mcp.tool()
async def get_greeting(name: str = "World") -> str:
    """
    Generate a personalized greeting message.

    Args:
        name: The name to greet (default: "World")

    Returns:
        A greeting message string
    """
    return f"Hello, {name}! Welcome to FastMCP."


@mcp.tool()
async def calculate_sum(numbers: List[float]) -> Dict[str, Any]:
    """
    Calculate the sum of a list of numbers.

    Args:
        numbers: A list of numbers to sum

    Returns:
        A dictionary containing the sum and count of numbers
    """
    if not numbers:
        return {"sum": 0, "count": 0, "error": "No numbers provided"}

    total = sum(numbers)
    return {"sum": total, "count": len(numbers), "average": total / len(numbers)}


@mcp.tool()
async def analyze_text(text: str) -> Dict[str, Any]:
    """
    Analyze text and return basic statistics.

    Args:
        text: The text to analyze

    Returns:
        A dictionary containing text statistics
    """
    words = text.split()
    characters = len(text)
    words_count = len(words)

    return {
        "characters": characters,
        "words": words_count,
        "lines": text.count("\n") + 1,
        "average_word_length": characters / words_count if words_count > 0 else 0,
    }


# ============================================================================
# RESOURCES - Data that can be accessed by the LLM
# ============================================================================


@mcp.resource("info://server/info")
async def get_server_info() -> str:
    """
    Provide information about this MCP server.

    Returns:
        Server information as a formatted string
    """
    info = {
        "name": "Example MCP Server",
        "version": "0.1.0",
        "description": "A boilerplate FastMCP server with example tools and resources",
        "features": [
            "Text analysis tools",
            "Mathematical calculations",
            "Resource management",
            "Custom prompts",
        ],
    }
    return json.dumps(info, indent=2)


@mcp.resource("data://example/stats")
async def get_example_stats() -> str:
    """
    Provide example statistics data.

    Returns:
        Example statistics as JSON string
    """
    stats = {
        "total_requests": 1000,
        "active_users": 42,
        "success_rate": 0.98,
        "average_response_time_ms": 150,
    }
    return json.dumps(stats, indent=2)


# ============================================================================
# PROMPTS - Predefined prompt templates for common tasks
# ============================================================================


@mcp.prompt()
async def code_review_prompt(language: str = "python") -> str:
    """
    Generate a code review prompt template.

    Args:
        language: The programming language to review

    Returns:
        A formatted code review prompt
    """
    return f"""You are an expert {language} code reviewer. Please review the following code:

Review Checklist:
1. Code quality and readability
2. Best practices adherence
3. Potential bugs or errors
4. Performance considerations
5. Security vulnerabilities
6. Documentation completeness

Please provide detailed feedback on each aspect.
"""


@mcp.prompt()
async def data_analysis_prompt(dataset_name: str = "dataset") -> str:
    """
    Generate a data analysis prompt template.

    Args:
        dataset_name: Name of the dataset to analyze

    Returns:
        A formatted data analysis prompt
    """
    return f"""Analyze the {dataset_name} dataset and provide insights:

Analysis Tasks:
1. Data Quality Assessment
   - Check for missing values
   - Identify outliers
   - Validate data types

2. Descriptive Statistics
   - Calculate summary statistics
   - Distribution analysis
   - Correlation analysis

3. Insights & Recommendations
   - Key findings
   - Actionable insights
   - Suggested next steps

Please proceed with the analysis.
"""


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    # Run the MCP server using stdio transport
    # This allows communication via standard input/output
    mcp.run("stdio")
