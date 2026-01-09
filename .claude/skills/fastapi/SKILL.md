---
name: fastapi
description: Build FastAPI applications from hello world to production level. Use when creating REST APIs, authentication systems, WebSocket applications, CRUD operations with databases (SQLite, PostgreSQL, MongoDB), or deploying Python web services. Covers project setup, database integration, JWT authentication, testing, Docker deployment, and production best practices. Triggers include "build a FastAPI", "create an API", "add authentication", "deploy to production", or any FastAPI-related development task. (project)
---

# FastAPI Development

Build modern, high-performance Python APIs with FastAPI using uv for dependency management.

## Quick Start

Initialize a new FastAPI project:

```bash
python scripts/init_project.py <project_name> --template [basic|crud|production]
```

**Templates:**
- `basic` - Hello world with basic endpoints
- `crud` - Full CRUD API with SQLite database
- `production` - Production-ready with auth, testing, Docker

**Example:**
```bash
python scripts/init_project.py myapi --template production
cd myapi
uv run uvicorn main:app --reload
```

Visit http://127.0.0.1:8000/docs for interactive API documentation.

## Development Levels

### 1. Hello World (Beginner)

For simple APIs and learning FastAPI basics.

**Common tasks:**
- Create basic endpoints
- Handle path and query parameters
- Define request/response models with Pydantic
- Generate automatic API documentation

**See:** [references/hello-world.md](references/hello-world.md)

### 2. Database Integration (Intermediate)

For CRUD APIs with persistent storage.

**Common tasks:**
- Set up SQLAlchemy with SQLite/PostgreSQL
- Define database models and relationships
- Implement CRUD operations
- Use database migrations with Alembic
- Integrate MongoDB with Motor

**See:** [references/database.md](references/database.md)

**Generate CRUD endpoints:**
```bash
python scripts/add_crud.py Product --fields "name:str,price:float,stock:int,available:bool"
```

### 3. Authentication (Advanced)

For secure APIs with user management.

**Common tasks:**
- Implement JWT authentication
- Create user registration and login
- Protect endpoints with dependencies
- Add role-based access control
- Integrate OAuth2 providers

**See:** [references/authentication.md](references/authentication.md)

### 4. Testing (Professional)

For reliable, well-tested applications.

**Common tasks:**
- Write unit and integration tests
- Test database operations
- Test authentication flows
- Mock external services
- Measure code coverage

**See:** [references/testing.md](references/testing.md)

### 5. Deployment (Production)

For deploying to production environments.

**Common tasks:**
- Containerize with Docker
- Configure production settings
- Set up reverse proxy (Nginx)
- Deploy to cloud platforms
- Implement monitoring and logging

**See:** [references/deployment.md](references/deployment.md)

## Project Structure

Choose the right structure for your project size:

- **Small** - Single main.py file
- **Medium** - app/ directory with models, schemas, crud
- **Large** - Full separation with api/, core/, services/, tests/

**See:** [references/project-structure.md](references/project-structure.md)

## Common Workflows

### Creating a New API

1. Initialize project with appropriate template
2. Define database models (if using database)
3. Create Pydantic schemas for validation
4. Implement CRUD operations
5. Add authentication if needed
6. Write tests
7. Deploy

### Adding New Endpoints

1. Define Pydantic schema for request/response
2. Create database model (if needed)
3. Implement CRUD operations
4. Create API endpoint
5. Add tests
6. Update documentation

### Adding Authentication

1. Install dependencies: `uv add python-jose[cryptography] passlib[bcrypt] python-multipart`
2. Create security utilities (password hashing, JWT tokens)
3. Define User model and schemas
4. Create auth endpoints (register, login)
5. Add authentication dependencies
6. Protect endpoints with dependencies

## Scripts

### init_project.py

Initialize a new FastAPI project with uv.

**Usage:**
```bash
python scripts/init_project.py <project_name> --template [basic|crud|production] --path <directory>
```

**Options:**
- `--template` - Project template: basic, crud, or production
- `--path` - Directory where project will be created (default: current directory)

**What it creates:**
- Basic: FastAPI app with hello world endpoints
- CRUD: Full CRUD API with SQLite database and SQLAlchemy
- Production: Auth, testing, Docker, structured layout

### add_crud.py

Generate CRUD boilerplate for a new model.

**Usage:**
```bash
python scripts/add_crud.py <ModelName> --fields "field1:type1,field2:type2,..."
```

**Supported types:** str, int, float, bool, datetime

**Example:**
```bash
python scripts/add_crud.py User --fields "name:str,email:str,age:int,is_active:bool"
```

**Generates:**
- SQLAlchemy model
- Pydantic schemas (base, create, response)
- FastAPI router with CRUD endpoints

## Best Practices

1. **Use uv** for fast, reliable dependency management
2. **Enable type hints** for better IDE support and validation
3. **Use Pydantic models** for automatic validation
4. **Separate concerns** - models, schemas, CRUD, routes
5. **Write tests** from the start
6. **Use dependency injection** for database sessions
7. **Add authentication** early if needed
8. **Version your API** with /api/v1 prefix
9. **Use async** when performing I/O operations
10. **Document endpoints** with docstrings and examples

## Reference Documentation

All detailed guides are in the `references/` directory:

- **[hello-world.md](references/hello-world.md)** - Basic FastAPI concepts and patterns
- **[database.md](references/database.md)** - SQLAlchemy, MongoDB, migrations
- **[authentication.md](references/authentication.md)** - JWT, OAuth2, API keys
- **[testing.md](references/testing.md)** - Pytest, fixtures, coverage
- **[deployment.md](references/deployment.md)** - Docker, cloud platforms, production config
- **[project-structure.md](references/project-structure.md)** - Organization patterns for all project sizes
