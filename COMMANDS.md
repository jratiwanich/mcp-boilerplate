# Quick Command Reference

A handy reference of all commands you'll need for this MCP boilerplate.

## 📦 Setup Commands

```bash
# Quick setup (recommended)
./setup.sh

# Manual setup
uv sync

# Install with dev dependencies
uv sync --extra dev

# Install uv if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 🚀 Running the Server

```bash
# Run locally
uv run server.py

# Run with Python directly (after uv sync)
python server.py
```

## 🐳 Docker Commands

```bash
# Build Docker image
docker build -t mcp-boilerplate .

# Run Docker container
docker run -i mcp-boilerplate

# Run with docker-compose
docker-compose up

# Run in background
docker-compose up -d

# Stop docker-compose
docker-compose down

# View logs
docker-compose logs -f

# Rebuild and run
docker-compose up --build
```

## 🧪 Testing Commands

```bash
# Run all tests
uv run pytest test_server.py

# Run with verbose output
uv run pytest test_server.py -v

# Run specific test
uv run pytest test_server.py::test_get_greeting -v

# Run with coverage
uv run pytest test_server.py --cov=server --cov-report=html

# Run tests in watch mode (if pytest-watch installed)
uv run ptw test_server.py
```

## 🔧 Code Quality Commands

```bash
# Format code with black
uv run black server.py test_server.py

# Check formatting without making changes
uv run black --check server.py

# Lint with ruff
uv run ruff check .

# Auto-fix ruff issues
uv run ruff check --fix .

# Type check with mypy (if installed)
uv run mypy server.py
```

## 📚 Dependency Commands

```bash
# Show installed packages
uv pip list

# Show dependency tree
uv pip tree

# Update dependencies
uv sync --upgrade

# Add new dependency
# Edit pyproject.toml, then:
uv sync

# Remove dependency
# Edit pyproject.toml, then:
uv sync
```

## 🔍 Inspection Commands

```bash
# List all files
ls -lah

# Show project structure
find . -type f -not -path '*/\.*' | head -20

# Count lines of code
wc -l server.py

# Show server info
cat server.py | grep -A 5 "FastMCP"

# Check Python version
python --version

# Check uv version
uv --version
```

## 🐞 Debugging Commands

```bash
# Run server with Python debugger
python -m pdb server.py

# Check imports
python -c "from mcp.server.fastmcp import FastMCP; print('OK')"

# Verbose Python output
python -v server.py

# Check syntax
python -m py_compile server.py
```

## 📊 Docker Debugging Commands

```bash
# List Docker images
docker images | grep mcp-boilerplate

# List running containers
docker ps

# List all containers
docker ps -a

# View container logs
docker logs <container-id>

# Execute command in container
docker exec -it <container-id> /bin/bash

# Inspect Docker image
docker inspect mcp-boilerplate

# Remove Docker image
docker rmi mcp-boilerplate

# Remove all stopped containers
docker container prune

# Show Docker disk usage
docker system df
```

## 🔄 Git Commands (if using version control)

```bash
# Initialize git repo
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: MCP boilerplate"

# Create .gitignore (already included)
cat .gitignore

# Check status
git status

# View changes
git diff
```

## 🌐 Environment Commands

```bash
# Show environment variables
env | grep PYTHON

# Activate virtual environment manually (if needed)
source .venv/bin/activate

# Deactivate virtual environment
deactivate

# Show Python path
which python

# Show installed location of packages
uv pip show mcp
```

## 📝 Documentation Commands

```bash
# View README
cat README.md | less

# View quick start
cat QUICKSTART.md

# View extending guide
cat EXTENDING.md

# Search documentation
grep -r "tool" *.md
```

## 🧹 Cleanup Commands

```bash
# Remove virtual environment
rm -rf .venv

# Remove Docker containers and images
docker-compose down --rmi all --volumes

# Remove Python cache
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# Remove test cache
rm -rf .pytest_cache

# Clean everything and start fresh
rm -rf .venv __pycache__ .pytest_cache
uv sync
```

## 🎯 Production Commands

```bash
# Build optimized Docker image
docker build -t mcp-boilerplate:latest --no-cache .

# Tag for registry
docker tag mcp-boilerplate:latest registry.example.com/mcp-boilerplate:latest

# Push to registry
docker push registry.example.com/mcp-boilerplate:latest

# Run in production mode
docker run -d --restart=unless-stopped mcp-boilerplate:latest

# Check server health
docker ps --filter name=mcp-boilerplate
```

## 🔐 Security Commands

```bash
# Scan Docker image for vulnerabilities
docker scout cves mcp-boilerplate:latest

# Check for outdated dependencies
uv pip list --outdated

# Audit dependencies (if using safety)
uv run safety check
```

## 📊 Performance Commands

```bash
# Profile server startup
time uv run server.py &

# Check Docker image size
docker images mcp-boilerplate --format "{{.Size}}"

# Monitor resource usage
docker stats <container-id>

# Check virtual environment size
du -sh .venv
```

## 🎨 Customization Commands

```bash
# Edit server
nano server.py
# or
code server.py

# Edit configuration
nano pyproject.toml

# Edit Dockerfile
nano Dockerfile

# Make scripts executable
chmod +x setup.sh
```

## ⚡ Quick Workflows

### Development Workflow
```bash
# 1. Make changes to server.py
# 2. Run tests
uv run pytest test_server.py -v
# 3. Format code
uv run black server.py
# 4. Run server
uv run server.py
```

### Docker Deployment Workflow
```bash
# 1. Test locally first
uv run server.py
# 2. Build Docker image
docker build -t mcp-boilerplate .
# 3. Test Docker image
docker run -i mcp-boilerplate
# 4. Deploy
docker-compose up -d
```

### Update Dependencies Workflow
```bash
# 1. Edit pyproject.toml
# 2. Sync dependencies
uv sync
# 3. Test
uv run pytest
# 4. Rebuild Docker
docker-compose build
```

## 💡 Tips

- Use `uv` commands for better performance over `pip`
- Always test locally before building Docker images
- Use `docker-compose` for easier container management
- Run tests after making changes
- Keep documentation updated
- Use virtual environments for isolation

## 🆘 Common Issues

```bash
# "uv not found"
curl -LsSf https://astral.sh/uv/install.sh | sh

# "Permission denied" on setup.sh
chmod +x setup.sh

# "Docker daemon not running"
# Start Docker Desktop or Docker daemon

# "Port already in use"
# Find and kill process: lsof -ti:PORT | xargs kill -9

# "Module not found"
uv sync
```

---

**Pro Tip**: Bookmark this file for quick reference! 📌

