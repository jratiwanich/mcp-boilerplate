# Extending Your MCP Server

This guide shows you how to extend the boilerplate with custom functionality.

## Table of Contents

1. [Adding Custom Tools](#adding-custom-tools)
2. [Adding Resources](#adding-resources)
3. [Adding Prompts](#adding-prompts)
4. [Working with External APIs](#working-with-external-apis)
5. [Database Integration](#database-integration)
6. [Error Handling](#error-handling)

## Adding Custom Tools

Tools are functions that the LLM can call to perform actions.

### Simple Tool Example

```python
@mcp.tool()
async def convert_temperature(celsius: float) -> Dict[str, float]:
    """
    Convert Celsius to Fahrenheit and Kelvin.
    
    Args:
        celsius: Temperature in Celsius
        
    Returns:
        Dictionary with conversions
    """
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15
    
    return {
        "celsius": celsius,
        "fahrenheit": fahrenheit,
        "kelvin": kelvin
    }
```

### Tool with Complex Input

```python
from typing import List, Dict

@mcp.tool()
async def process_data(
    data: List[Dict[str, Any]],
    operation: str = "sum",
    field: str = "value"
) -> Dict[str, Any]:
    """
    Process a list of data objects.
    
    Args:
        data: List of dictionaries containing data
        operation: Operation to perform (sum, avg, max, min)
        field: Field to operate on
        
    Returns:
        Result of the operation
    """
    values = [item.get(field, 0) for item in data]
    
    operations = {
        "sum": sum(values),
        "avg": sum(values) / len(values) if values else 0,
        "max": max(values) if values else 0,
        "min": min(values) if values else 0
    }
    
    return {
        "operation": operation,
        "field": field,
        "result": operations.get(operation, 0),
        "count": len(values)
    }
```

### Tool with Error Handling

```python
@mcp.tool()
async def divide_numbers(a: float, b: float) -> Dict[str, Any]:
    """
    Divide two numbers with error handling.
    
    Args:
        a: Numerator
        b: Denominator
        
    Returns:
        Result or error message
    """
    if b == 0:
        return {
            "success": False,
            "error": "Division by zero is not allowed",
            "result": None
        }
    
    return {
        "success": True,
        "error": None,
        "result": a / b
    }
```

## Adding Resources

Resources expose data that the LLM can read.

### Static Resource

```python
@mcp.resource("config://app/settings")
async def get_app_settings() -> str:
    """
    Provide application settings.
    
    Returns:
        JSON string of settings
    """
    settings = {
        "version": "1.0.0",
        "environment": "production",
        "features": {
            "analytics": True,
            "debug": False
        }
    }
    return json.dumps(settings, indent=2)
```

### Dynamic Resource from File

```python
from pathlib import Path

@mcp.resource("file://data/users")
async def get_user_data() -> str:
    """
    Read user data from a file.
    
    Returns:
        User data as JSON string
    """
    data_file = Path("data/users.json")
    
    if not data_file.exists():
        return json.dumps({"error": "Data file not found"})
    
    with open(data_file, "r") as f:
        return f.read()
```

### Resource with Parameters

```python
@mcp.resource("metrics://system/{metric_name}")
async def get_system_metric(metric_name: str) -> str:
    """
    Get system metrics by name.
    
    Args:
        metric_name: Name of the metric to retrieve
        
    Returns:
        Metric data as JSON string
    """
    metrics = {
        "cpu": {"usage": 45.2, "cores": 8},
        "memory": {"used": 8192, "total": 16384},
        "disk": {"used": 102400, "total": 512000}
    }
    
    metric = metrics.get(metric_name, {"error": "Metric not found"})
    return json.dumps(metric, indent=2)
```

## Adding Prompts

Prompts are templates that help guide the LLM's responses.

### Simple Prompt

```python
@mcp.prompt()
async def debug_prompt(error_type: str = "general") -> str:
    """
    Generate a debugging prompt.
    
    Args:
        error_type: Type of error to debug
        
    Returns:
        Formatted debugging prompt
    """
    return f"""I need help debugging a {error_type} error.

Please help me:
1. Identify the root cause
2. Suggest potential fixes
3. Provide best practices to avoid this in the future

Error details:
"""
```

### Multi-Section Prompt

```python
@mcp.prompt()
async def api_design_prompt(endpoint: str, method: str = "GET") -> str:
    """
    Generate an API design review prompt.
    
    Args:
        endpoint: The API endpoint to review
        method: HTTP method
        
    Returns:
        Formatted API design prompt
    """
    return f"""Review this API endpoint design:

Endpoint: {method} {endpoint}

Please evaluate:

## 1. RESTful Design
- Does it follow REST principles?
- Is the naming convention appropriate?
- Is the HTTP method correct?

## 2. Security
- What authentication is needed?
- Are there any security concerns?
- What rate limiting should be applied?

## 3. Performance
- How can we optimize this endpoint?
- What caching strategy should we use?
- What are the potential bottlenecks?

## 4. Documentation
- What request parameters are needed?
- What response format should we use?
- What error codes should we return?

Please provide detailed recommendations.
"""
```

## Working with External APIs

### HTTP Request Tool

```python
import httpx

@mcp.tool()
async def fetch_data(url: str, method: str = "GET") -> Dict[str, Any]:
    """
    Make HTTP requests to external APIs.
    
    Args:
        url: URL to fetch
        method: HTTP method (GET, POST, etc.)
        
    Returns:
        Response data and status
    """
    try:
        async with httpx.AsyncClient() as client:
            if method.upper() == "GET":
                response = await client.get(url)
            elif method.upper() == "POST":
                response = await client.post(url)
            else:
                return {"error": f"Unsupported method: {method}"}
            
            return {
                "status_code": response.status_code,
                "data": response.json() if response.headers.get("content-type") == "application/json" else response.text,
                "success": response.is_success
            }
    except Exception as e:
        return {
            "error": str(e),
            "success": False
        }
```

## Database Integration

### SQLite Example

```python
import aiosqlite

@mcp.tool()
async def query_database(query: str) -> Dict[str, Any]:
    """
    Execute a SELECT query on the database.
    
    Args:
        query: SQL SELECT query
        
    Returns:
        Query results
    """
    # Basic SQL injection prevention
    if not query.strip().upper().startswith("SELECT"):
        return {"error": "Only SELECT queries are allowed"}
    
    try:
        async with aiosqlite.connect("data.db") as db:
            async with db.execute(query) as cursor:
                rows = await cursor.fetchall()
                columns = [description[0] for description in cursor.description]
                
                results = [
                    dict(zip(columns, row))
                    for row in rows
                ]
                
                return {
                    "success": True,
                    "count": len(results),
                    "data": results
                }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
```

## Error Handling

### Comprehensive Error Handling Pattern

```python
from enum import Enum

class ErrorCode(Enum):
    INVALID_INPUT = "INVALID_INPUT"
    NOT_FOUND = "NOT_FOUND"
    PERMISSION_DENIED = "PERMISSION_DENIED"
    INTERNAL_ERROR = "INTERNAL_ERROR"

@mcp.tool()
async def robust_operation(input_data: str) -> Dict[str, Any]:
    """
    Example tool with comprehensive error handling.
    
    Args:
        input_data: Input to process
        
    Returns:
        Operation result with error handling
    """
    # Validate input early
    if not input_data or not input_data.strip():
        return {
            "success": False,
            "error_code": ErrorCode.INVALID_INPUT.value,
            "message": "Input data cannot be empty",
            "data": None
        }
    
    try:
        # Process the data
        result = process_input(input_data)
        
        # Check if result exists
        if result is None:
            return {
                "success": False,
                "error_code": ErrorCode.NOT_FOUND.value,
                "message": "No data found for the given input",
                "data": None
            }
        
        # Success case
        return {
            "success": True,
            "error_code": None,
            "message": "Operation completed successfully",
            "data": result
        }
        
    except PermissionError as e:
        return {
            "success": False,
            "error_code": ErrorCode.PERMISSION_DENIED.value,
            "message": "Permission denied",
            "data": None
        }
    except Exception as e:
        # Log the error for debugging
        print(f"Unexpected error: {str(e)}")
        return {
            "success": False,
            "error_code": ErrorCode.INTERNAL_ERROR.value,
            "message": "An internal error occurred",
            "data": None
        }

def process_input(data: str) -> Any:
    """Helper function to process input."""
    # Your processing logic here
    return data.upper()
```

## Testing Your Extensions

Always test your new tools:

```python
# In test_server.py

@pytest.mark.asyncio
async def test_your_custom_tool():
    """Test your custom tool."""
    result = await mcp._tool_manager._tools["your_tool_name"].fn(
        param1="value1"
    )
    assert result["success"] == True
    assert "expected_key" in result
```

## Best Practices

1. **Always use type hints** - Helps with validation and IDE support
2. **Provide clear docstrings** - The LLM uses these to understand your tools
3. **Handle errors gracefully** - Return error information in the response
4. **Use async/await** - For I/O operations and external calls
5. **Validate inputs** - Check parameters before processing
6. **Return structured data** - Use dictionaries with consistent keys
7. **Keep tools focused** - Each tool should do one thing well
8. **Document parameters** - Clear Args and Returns in docstrings
9. **Test thoroughly** - Write tests for all custom functionality
10. **Log appropriately** - Use logging for debugging and monitoring

## Example: Complete Feature

Here's a complete example adding a weather feature:

```python
import httpx

@mcp.tool()
async def get_weather(city: str, units: str = "metric") -> Dict[str, Any]:
    """
    Get weather information for a city.
    
    Args:
        city: Name of the city
        units: Units system (metric or imperial)
        
    Returns:
        Weather information
    """
    if not city or not city.strip():
        return {"error": "City name is required", "success": False}
    
    # In production, use environment variables for API keys
    api_key = "your_api_key"
    url = f"https://api.openweathermap.org/data/2.5/weather"
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                url,
                params={"q": city, "appid": api_key, "units": units}
            )
            
            if response.status_code != 200:
                return {
                    "error": "Failed to fetch weather data",
                    "success": False
                }
            
            data = response.json()
            return {
                "success": True,
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "description": data["weather"][0]["description"],
                "humidity": data["main"]["humidity"],
                "units": units
            }
    except Exception as e:
        return {"error": str(e), "success": False}

@mcp.resource("weather://current/{city}")
async def current_weather(city: str) -> str:
    """Resource to expose current weather."""
    result = await get_weather(city)
    return json.dumps(result, indent=2)

@mcp.prompt()
async def weather_analysis_prompt(city: str) -> str:
    """Prompt for weather analysis."""
    return f"""Analyze the weather in {city} and provide:

1. Current conditions summary
2. Recommendations for outdoor activities
3. What to wear based on the temperature
4. Any weather warnings or alerts to be aware of

Please provide a comprehensive analysis.
"""
```

Now add these to your `server.py` and test them!

## Next Steps

1. Identify what functionality you need
2. Choose the appropriate pattern (tool, resource, or prompt)
3. Implement with proper error handling
4. Add tests
5. Update documentation
6. Deploy and test in production

Happy extending! 🚀

