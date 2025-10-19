# Quick Start Guide

Get your MCP server running in minutes!

## Option 1: Quick Setup (Recommended)

```bash
# Run the setup script
./setup.sh

# Start the server
uv run server.py
```

## Option 2: Manual Setup

```bash
# Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync

# Run the server
uv run server.py
```

## Option 3: Docker

```bash
# Build and run
docker build -t mcp-boilerplate .
docker run -i mcp-boilerplate

# Or use docker-compose
docker-compose up
```

## Testing the Server

Once running, the server communicates via stdio. You can:

1. **Test with an MCP client** (like Claude Desktop)
2. **Run unit tests:**
   ```bash
   uv run pytest test_server.py -v
   ```

## Available Tools

Try these tools once connected:

- **get_greeting**: `{"name": "Alice"}`
- **calculate_sum**: `{"numbers": [1, 2, 3, 4, 5]}`
- **analyze_text**: `{"text": "Your text here"}`

## Available Resources

Access these resources:

- **info://server/info** - Server information
- **data://example/stats** - Example statistics

## Available Prompts

Use these prompt templates:

- **code_review_prompt** - `{"language": "python"}`
- **data_analysis_prompt** - `{"dataset_name": "my_dataset"}`

## Next Steps

1. Customize `server.py` with your own tools
2. Add your business logic
3. Update the README with your specific use case
4. Deploy using Docker or your preferred method

## Troubleshooting

**Server won't start?**
- Check Python version: `python --version` (need 3.12+)
- Reinstall dependencies: `uv sync`

**Docker build fails?**
- Ensure Docker is running
- Try: `docker system prune` to clean up

**Tests failing?**
- Install dev dependencies: `uv sync --extra dev`
- Check Python version compatibility

Need help? Check the full [README.md](README.md) for detailed documentation.

