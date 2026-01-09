# Task Management CRUD Application

A complete task management application built with FastAPI and SQLModel.

## Features

- User management (create, read users)
- Task CRUD operations (create, read, update, delete)
- Task filtering by user and completion status
- RESTful API with automatic documentation
- SQLModel for type-safe database operations
- Support for SQLite (development) and PostgreSQL (production)

## Quick Start

### 1. Install Dependencies

```bash
uv sync
```

### 2. Configure Database

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` to configure your database (default is SQLite).

### 3. Run the Application

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at http://localhost:8000

### 4. View API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

### Users

- `POST /users` - Create a new user
- `GET /users` - List all users
- `GET /users/{user_id}` - Get a specific user
- `GET /users/{user_id}/tasks` - Get all tasks for a user

### Tasks

- `POST /tasks` - Create a new task
- `GET /tasks` - List all tasks (with optional filters)
- `GET /tasks/{task_id}` - Get a specific task
- `PATCH /tasks/{task_id}` - Update a task
- `DELETE /tasks/{task_id}` - Delete a task

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application and routes
│   ├── models.py        # SQLModel database models
│   ├── database.py      # Database configuration
│   └── config.py        # Application settings
├── .env.example         # Example environment variables
├── pyproject.toml       # Project dependencies
└── README.md            # This file
```

## Development

### Adding Migrations (Optional)

Install Alembic:

```bash
uv add alembic
```

Initialize Alembic:

```bash
uv run alembic init alembic
```

See the SQLModel skill's migration reference for more details.

### Running Tests

Install test dependencies:

```bash
uv sync --extra dev
```

Run tests:

```bash
uv run pytest
```

## Database Options

### SQLite (Default)

```env
DATABASE_URL=sqlite:///./database.db
```

### PostgreSQL

```env
DATABASE_URL=postgresql://username:password@localhost:5432/taskdb
```

Install PostgreSQL driver:

```bash
uv sync --extra postgres
```

## Customization

This template provides a starting point. Customize it by:

1. Adding authentication and authorization
2. Implementing additional models and relationships
3. Adding data validation rules
4. Implementing pagination for large datasets
5. Adding search and filtering capabilities
6. Setting up database migrations with Alembic

## License

MIT
