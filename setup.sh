#!/bin/bash
# Quick setup script for MCP Boilerplate

set -e

echo "🚀 Setting up MCP Boilerplate..."

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "❌ uv is not installed. Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    echo "✅ uv installed successfully"
fi

# Sync dependencies
echo "📦 Installing dependencies..."
uv sync

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run the server:"
echo "  uv run server.py"
echo ""
echo "To build and run with Docker:"
echo "  docker build -t mcp-boilerplate ."
echo "  docker run -i mcp-boilerplate"
echo ""
echo "Or use docker-compose:"
echo "  docker-compose up"
echo ""

