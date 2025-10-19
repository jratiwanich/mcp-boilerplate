# Dockerfile for FastMCP Server
# Use Python 3.12 slim image for smaller container size
FROM python:3.12-slim-bookworm

# Install uv package manager from official distroless image
# uv is a fast Python package installer and resolver
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set the working directory in the container
WORKDIR /app

# Copy project definition files
# These files define dependencies and project metadata
COPY pyproject.toml README.md ./

# Install dependencies using uv sync
# --mount=type=cache optimizes Docker layer caching
# --no-install-project skips installing the project code in this layer
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --no-install-project

# Copy the application code into the container
COPY server.py .

# Install the project itself using uv sync
# This makes the project available in the uv-managed environment
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync

# Define the command to run the MCP server
# Uses uv run to execute within the managed environment
CMD ["uv", "run", "server.py"]

# Optional: Add healthcheck (uncomment if needed)
# HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
#   CMD python -c "import sys; sys.exit(0)"

# Optional: Set environment variables (uncomment if needed)
# ENV PYTHONUNBUFFERED=1
# ENV MCP_SERVER_NAME="Example MCP Server"

