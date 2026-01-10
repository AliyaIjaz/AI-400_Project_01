# Task Manager API

A RESTful API for task management built with FastAPI, SQLModel, and PostgreSQL.
YouTube link showing working api. https://youtu.be/hCL7WbmDqVI

## Features

- **CRUD Operations**: Create, Read, Update, and Delete tasks
- **PostgreSQL Database**: Persistent storage with SQLModel ORM
- **Environment Variables**: Secure configuration using environment variables
- **Input Validation**: Automatic validation with Pydantic models
- **Comprehensive Tests**: 32 pytest tests covering all endpoints
- **API Documentation**: Auto-generated interactive docs with Swagger UI

## Tech Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **SQLModel**: SQL database ORM with Python type annotations
- **PostgreSQL**: Robust relational database
- **Pydantic**: Data validation using Python type annotations
- **pytest**: Testing framework with 100% test coverage
- **uvicorn**: ASGI server for running the application

## Project Structure

```
task_manager/
├── app/
│   ├── __init__.py
│   ├── config.py          # Configuration and environment variables
│   ├── database.py        # Database connection and session management
│   └── models.py          # SQLModel data models
├── tests/
│   ├── __init__.py
│   ├── conftest.py        # Pytest fixtures and test configuration
│   └── test_tasks.py      # Comprehensive API tests (32 tests)
├── main.py                # FastAPI application and endpoints
├── .env                   # Environment variables (not in git)
├── .env.example           # Example environment variables
├── pyproject.toml         # Project dependencies and configuration
└── README.md              # This file
```

## Installation

### Prerequisites

- Python 3.13+
- PostgreSQL database
- uv (recommended) or pip

### Setup

1. **Clone the repository** (or navigate to the project directory)

2. **Install dependencies using uv:**
   ```bash
   cd task_manager
   uv sync
   ```

   Or using pip:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**

   Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

   Edit `.env` and update the database connection:
   ```env
   DATABASE_URL=postgresql://username:password@localhost:5432/task_manager_db
   APP_NAME=Task Manager API
   DEBUG=True
   ```

4. **Create the PostgreSQL database:**
   ```bash
   createdb task_manager_db
   ```

   Or using psql:
   ```sql
   CREATE DATABASE task_manager_db;
   ```

## Running the Application

### Development Server

Start the development server with auto-reload:

```bash
uv run uvicorn main:app --reload
```

Or without uv:
```bash
uvicorn main:app --reload
```

The API will be available at: **http://127.0.0.1:8000**

### Interactive API Documentation

FastAPI provides automatic interactive API documentation:

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## API Endpoints

### Root Endpoint

**GET /**
- Returns a welcome message

### Task Endpoints

#### Create Task
**POST /tasks/**
- Create a new task
- Request body:
  ```json
  {
    "title": "Complete assignment",
    "description": "Finish the FastAPI CRUD project"
  }
  ```
- Response: `201 Created` with task details including ID

#### Get All Tasks
**GET /tasks/**
- Retrieve all tasks with pagination
- Query parameters:
  - `skip` (optional): Number of tasks to skip (default: 0)
  - `limit` (optional): Maximum number of tasks to return (default: 100)
- Response: `200 OK` with array of tasks

#### Get Single Task
**GET /tasks/{task_id}**
- Retrieve a specific task by ID
- Response: `200 OK` with task details or `404 Not Found`

#### Update Task
**PUT /tasks/{task_id}**
- Update an existing task (partial updates supported)
- Request body:
  ```json
  {
    "title": "Updated title",
    "description": "Updated description"
  }
  ```
- Response: `200 OK` with updated task or `404 Not Found`

#### Delete Task
**DELETE /tasks/{task_id}**
- Delete a task by ID
- Response: `200 OK` with success message or `404 Not Found`

## Data Model

### Task

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | integer | Auto | Unique identifier (primary key) |
| title | string | Yes | Task title (1-255 characters) |
| description | string | No | Task description (max 1000 characters) |

**Validation Rules:**
- `title`: Cannot be empty or whitespace-only
- `description`: Optional, can be null

## Running Tests

The project includes comprehensive tests covering all CRUD operations and edge cases.

### Run All Tests

```bash
uv run pytest
```

Or with verbose output:
```bash
uv run pytest -v
```

### Run Specific Test File

```bash
uv run pytest tests/test_tasks.py
```

### Test Coverage

The test suite includes 32 tests covering:
- ✅ All CRUD operations (Create, Read, Update, Delete)
- ✅ Validation and error handling
- ✅ Edge cases (empty data, non-existent IDs, etc.)
- ✅ Pagination functionality
- ✅ Complete task lifecycle integration tests

## Environment Variables

The application uses environment variables for configuration:

| Variable | Description | Example |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL connection string | `postgresql://user:pass@localhost:5432/dbname` |
| APP_NAME | Application name | `Task Manager API` |
| DEBUG | Enable debug mode | `True` or `False` |

**Security Note**: Never commit the `.env` file to version control. Use `.env.example` as a template.

## Development

### Database Migrations

The application automatically creates tables on startup using SQLModel. For production, consider using Alembic for database migrations.

### Adding New Features

1. **Update models** in `app/models.py`
2. **Update endpoints** in `main.py`
3. **Add tests** in `tests/test_tasks.py`
4. **Run tests** to ensure everything works

## Production Deployment

For production deployment:

1. Set `DEBUG=False` in environment variables
2. Use a production ASGI server (e.g., Gunicorn with Uvicorn workers)
3. Set up proper database migrations with Alembic
4. Configure HTTPS and reverse proxy (e.g., Nginx)
5. Use environment-specific configuration
6. Set up monitoring and logging

Example production command:
```bash
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## License

This project is for educational purposes.

## Author

Built with FastAPI, SQLModel, and pytest following best practices.

