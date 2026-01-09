---
name: sqlmodel
description: Design and manage databases for Python projects using SQLModel with FastAPI integration. Use when building CRUD applications, defining database models, setting up relationships, implementing database operations, integrating with FastAPI, configuring database connections (SQLite/PostgreSQL), writing tests, or managing migrations with Alembic. Triggers include "create a database", "build a CRUD app", "add database models", "set up SQLModel", "database migrations", or any database-related development tasks in Python.
---

# SQLModel Database Management

Design and manage type-safe databases for Python projects using SQLModel. This skill covers everything from basic model definition to production-ready FastAPI applications with comprehensive testing.

## Quick Start

### Basic SQLModel Setup

```python
from sqlmodel import SQLModel, Field, create_engine

# Define a model
class Task(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    is_completed: bool = False

# Create database and tables
engine = create_engine("sqlite:///database.db")
SQLModel.metadata.create_all(engine)
```

### Complete CRUD Application Template

Use the task-app-template in `assets/` for a production-ready starter:

```bash
# Copy template to your project
cp -r assets/task-app-template/* ./

# Install dependencies
uv sync

# Run the application
uv run uvicorn app.main:app --reload
```

The template includes:
- Complete User and Task models with relationships
- FastAPI CRUD endpoints with validation
- Database configuration with environment variables
- Request/response models separated from database models
- Production-ready structure

## Core Workflows

### 1. Model Definition

Define database models with proper types, constraints, and relationships.

**See:** `references/models.md` for comprehensive patterns covering:
- Field types and constraints
- Validation with Pydantic
- One-to-many and many-to-many relationships
- Indexes and unique constraints
- Soft deletes and timestamps
- Model inheritance

### 2. CRUD Operations

Implement create, read, update, and delete operations with SQLModel sessions.

**See:** `references/crud.md` for detailed patterns including:
- Session management
- Single and bulk operations
- Filtering and pagination
- Joins and relationship loading
- Transaction management
- Error handling

### 3. FastAPI Integration

Build REST APIs with FastAPI and SQLModel for type-safe database operations.

**See:** `references/fastapi.md` for integration patterns covering:
- Database setup and dependency injection
- Async sessions for better performance
- Complete CRUD endpoints
- Separate request/response models
- Error handling and validation
- Pagination helpers

### 4. Database Migrations

Manage schema changes with Alembic for version-controlled database evolution.

**See:** `references/migrations.md` for migration workflows including:
- Alembic setup and configuration
- Auto-generating migrations
- Common operations (add/modify/drop columns, indexes, constraints)
- Data migrations
- Rollback procedures

### 5. Testing

Write comprehensive tests with pytest using in-memory databases and fixtures.

**See:** `references/testing.md` for testing patterns covering:
- Test database setup with in-memory SQLite
- Pytest fixtures for models and sessions
- Testing CRUD operations and relationships
- FastAPI endpoint testing
- Async testing
- Test data factories

### 6. Database Connections

Configure connections for different environments and databases.

**See:** `references/connections.md` for connection management including:
- SQLite configuration (development/testing)
- PostgreSQL setup with connection pooling
- Async engines for high concurrency
- Environment-based configuration
- Connection health checks

## Utility Scripts

### Initialize Database

Create all database tables from your models:

```bash
python scripts/init_db.py
python scripts/init_db.py --database-url postgresql://user:pass@localhost/dbname
```

### Create Sample Data

Populate database with test data (customize the script for your models):

```bash
python scripts/create_sample_data.py
python scripts/create_sample_data.py --count 50
```

## When to Use Each Resource

**Use the template** (`assets/task-app-template/`) when:
- Starting a new CRUD application
- Need a reference implementation
- Want production-ready project structure

**Read references** when:
- Learning specific patterns (models, CRUD, FastAPI, etc.)
- Implementing complex features (migrations, relationships, testing)
- Need detailed examples for specific scenarios

**Run scripts** when:
- Initializing a new database
- Creating test data for development

## Common Workflows

### Building a New CRUD App

1. Copy the task-app-template as starting point
2. Modify models in `app/models.py` for your domain
3. Update CRUD endpoints in `app/main.py`
4. Configure database in `.env`
5. Run migrations if using Alembic
6. Test with pytest

### Adding a New Model

1. Define model in `app/models.py` with proper fields and relationships
2. Create request/response models (Create, Read, Update)
3. Add CRUD endpoints in `app/main.py`
4. Generate migration: `alembic revision --autogenerate -m "Add model"`
5. Apply migration: `alembic upgrade head`
6. Write tests in `tests/`

### Switching from SQLite to PostgreSQL

1. Install PostgreSQL driver: `uv add psycopg2-binary`
2. Update `DATABASE_URL` in `.env`: `postgresql://user:pass@localhost/dbname`
3. Run migrations to create tables in PostgreSQL
4. Test connection and basic operations

## Database Choice Guide

**SQLite** - Use for:
- Local development
- Testing (in-memory: `sqlite:///:memory:`)
- Small applications
- Prototyping

**PostgreSQL** - Use for:
- Production deployments
- Applications requiring concurrency
- Advanced features (full-text search, JSON operations)
- Scalable applications

## Best Practices

1. **Separate models**: Use different models for database (table=True), requests (Create), and responses (Read)
2. **Use relationships**: Define relationships with `Relationship()` for type-safe navigation
3. **Validate data**: Add Pydantic validators for business rules
4. **Index frequently queried fields**: Add `index=True` to foreign keys and search fields
5. **Use migrations**: Track schema changes with Alembic for production databases
6. **Test with in-memory databases**: Fast, isolated tests with SQLite in-memory
7. **Use async for scale**: AsyncSession and async engines for high-concurrency applications
8. **Connection pooling**: Configure pool_size and max_overflow for production
9. **Handle errors gracefully**: Catch IntegrityError, ValidationError, and database exceptions
10. **Document your API**: Use response_model and proper HTTP status codes

## Project Structure Recommendation

```
project/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app and routes
│   ├── models.py        # Database models
│   ├── database.py      # Database config and session
│   └── config.py        # Settings and environment
├── tests/
│   ├── conftest.py      # Pytest fixtures
│   └── test_*.py        # Test files
├── alembic/             # Migrations (if using Alembic)
│   └── versions/
├── .env                 # Environment variables
└── pyproject.toml       # Dependencies
```
