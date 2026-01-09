# Database Connection Management

## Table of Contents
- SQLite Configuration
- PostgreSQL Configuration
- Connection Pooling
- Async Engines
- Environment-Based Configuration
- Connection Best Practices

## SQLite Configuration

### Basic SQLite Setup

```python
from sqlmodel import create_engine

# Local file database
DATABASE_URL = "sqlite:///./database.db"

engine = create_engine(
    DATABASE_URL,
    echo=True,  # Log SQL queries
    connect_args={"check_same_thread": False}  # Allow multi-threading
)
```

### In-Memory SQLite (Testing)

```python
from sqlmodel import create_engine
from sqlmodel.pool import StaticPool

# In-memory database (data lost when connection closes)
engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool  # Reuse same connection
)
```

### SQLite with WAL Mode (Better Concurrency)

```python
from sqlmodel import create_engine
from sqlalchemy import event

DATABASE_URL = "sqlite:///./database.db"

engine = create_engine(DATABASE_URL)

# Enable WAL mode for better concurrent access
@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_conn, connection_record):
    cursor = dbapi_conn.cursor()
    cursor.execute("PRAGMA journal_mode=WAL")
    cursor.execute("PRAGMA synchronous=NORMAL")
    cursor.close()
```

## PostgreSQL Configuration

### Basic PostgreSQL Setup

```python
from sqlmodel import create_engine

# PostgreSQL connection string
DATABASE_URL = "postgresql://username:password@localhost:5432/database_name"

engine = create_engine(
    DATABASE_URL,
    echo=True,  # Log SQL queries
    pool_pre_ping=True  # Verify connections before using
)
```

### PostgreSQL with Connection Pool

```python
from sqlmodel import create_engine

DATABASE_URL = "postgresql://username:password@localhost:5432/database_name"

engine = create_engine(
    DATABASE_URL,
    pool_size=5,  # Maximum number of permanent connections
    max_overflow=10,  # Maximum number of temporary connections
    pool_timeout=30,  # Seconds to wait before giving up on getting a connection
    pool_recycle=3600,  # Recycle connections after 1 hour
    pool_pre_ping=True  # Check connection health before using
)
```

### PostgreSQL with SSL

```python
from sqlmodel import create_engine

DATABASE_URL = "postgresql://username:password@localhost:5432/database_name?sslmode=require"

engine = create_engine(DATABASE_URL)
```

## Connection Pooling

### Understanding Connection Pools

Connection pooling reuses database connections instead of creating new ones for each request, improving performance.

```python
from sqlmodel import create_engine

engine = create_engine(
    DATABASE_URL,
    # Pool configuration
    pool_size=10,           # Persistent connections in pool
    max_overflow=20,        # Additional temporary connections allowed
    pool_timeout=30,        # Wait time for available connection
    pool_recycle=3600,      # Recycle connections after 1 hour
    pool_pre_ping=True      # Test connection before using
)
```

### Disable Connection Pooling

```python
from sqlmodel import create_engine
from sqlalchemy.pool import NullPool

# No connection pooling (each request creates new connection)
engine = create_engine(
    DATABASE_URL,
    poolclass=NullPool
)
```

### Static Pool (Single Connection)

```python
from sqlmodel import create_engine
from sqlmodel.pool import StaticPool

# Single connection shared across all requests (testing only)
engine = create_engine(
    "sqlite:///:memory:",
    poolclass=StaticPool
)
```

## Async Engines

### Async SQLite

```python
from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession

# Async SQLite requires aiosqlite
DATABASE_URL = "sqlite+aiosqlite:///./database.db"

async_engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    future=True
)

# Create tables
async with async_engine.begin() as conn:
    await conn.run_sync(SQLModel.metadata.create_all)
```

### Async PostgreSQL

```python
from sqlalchemy.ext.asyncio import create_async_engine

# Async PostgreSQL requires asyncpg
DATABASE_URL = "postgresql+asyncpg://username:password@localhost:5432/database_name"

async_engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    future=True,
    pool_size=5,
    max_overflow=10
)
```

### Async Session Usage

```python
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select

async def get_tasks():
    """Example async database operation."""
    async with AsyncSession(async_engine) as session:
        result = await session.execute(select(Task))
        tasks = result.scalars().all()
        return tasks
```

## Environment-Based Configuration

### Using Environment Variables

```python
import os
from sqlmodel import create_engine

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./database.db")

engine = create_engine(DATABASE_URL, echo=True)
```

### Configuration Class

```python
# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///./database.db"
    db_echo: bool = True
    db_pool_size: int = 5
    db_max_overflow: int = 10

    class Config:
        env_file = ".env"

settings = Settings()

# app/database.py
from app.config import settings
from sqlmodel import create_engine

engine = create_engine(
    settings.database_url,
    echo=settings.db_echo,
    pool_size=settings.db_pool_size,
    max_overflow=settings.db_max_overflow
)
```

### Environment-Specific Configurations

```python
# .env.development
DATABASE_URL=sqlite:///./dev.db
DB_ECHO=true

# .env.production
DATABASE_URL=postgresql://user:pass@prod-host:5432/dbname
DB_ECHO=false
DB_POOL_SIZE=20
DB_MAX_OVERFLOW=40
```

## Connection Best Practices

### Session Management Pattern

```python
# app/database.py
from sqlmodel import Session, create_engine
from contextlib import contextmanager
from typing import Generator

engine = create_engine(DATABASE_URL)

def get_session() -> Generator[Session, None, None]:
    """Get database session using context manager."""
    with Session(engine) as session:
        yield session

# Usage
def create_task(title: str):
    with Session(engine) as session:
        task = Task(title=title)
        session.add(task)
        session.commit()
        return task
```

### FastAPI Dependency Pattern

```python
# app/database.py
from sqlmodel import Session

def get_session():
    """FastAPI dependency for database session."""
    with Session(engine) as session:
        yield session

# app/main.py
from fastapi import Depends
from app.database import get_session

@app.get("/tasks")
def get_tasks(session: Session = Depends(get_session)):
    return session.exec(select(Task)).all()
```

### Connection Health Checks

```python
from sqlmodel import Session, select

def check_database_connection() -> bool:
    """Verify database connection is working."""
    try:
        with Session(engine) as session:
            session.exec(select(1)).one()
        return True
    except Exception:
        return False
```

### Graceful Shutdown

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifespan."""
    # Startup: Create tables
    SQLModel.metadata.create_all(engine)
    yield
    # Shutdown: Dispose engine
    engine.dispose()

app = FastAPI(lifespan=lifespan)
```

### Connection URL Formats

```python
# SQLite
"sqlite:///./database.db"              # Relative path
"sqlite:////absolute/path/database.db"  # Absolute path
"sqlite:///:memory:"                    # In-memory

# PostgreSQL
"postgresql://user:pass@localhost/dbname"
"postgresql://user:pass@localhost:5432/dbname"
"postgresql+asyncpg://user:pass@localhost/dbname"  # Async

# PostgreSQL with options
"postgresql://user:pass@localhost/dbname?sslmode=require"
"postgresql://user:pass@localhost/dbname?connect_timeout=10"

# MySQL
"mysql://user:pass@localhost/dbname"
"mysql+pymysql://user:pass@localhost/dbname"
"mysql+aiomysql://user:pass@localhost/dbname"  # Async
```

## Common Patterns

### Multiple Databases

```python
# app/database.py
from sqlmodel import create_engine

# Primary database
primary_engine = create_engine("postgresql://localhost/primary")

# Analytics database
analytics_engine = create_engine("postgresql://localhost/analytics")

def get_primary_session():
    with Session(primary_engine) as session:
        yield session

def get_analytics_session():
    with Session(analytics_engine) as session:
        yield session
```

### Read Replica Pattern

```python
import random
from sqlmodel import create_engine

# Write database
write_engine = create_engine("postgresql://localhost/primary")

# Read replicas
read_engines = [
    create_engine("postgresql://replica1/primary"),
    create_engine("postgresql://replica2/primary"),
]

def get_write_session():
    """Session for writes."""
    with Session(write_engine) as session:
        yield session

def get_read_session():
    """Session for reads (load balanced)."""
    engine = random.choice(read_engines)
    with Session(engine) as session:
        yield session
```

## Troubleshooting

### Connection Timeout Issues

```python
# Increase timeout
engine = create_engine(
    DATABASE_URL,
    pool_timeout=60,  # Wait up to 60 seconds
    connect_args={"connect_timeout": 10}  # Connection attempt timeout
)
```

### Too Many Connections

```python
# Reduce pool size
engine = create_engine(
    DATABASE_URL,
    pool_size=5,      # Reduce from default 10
    max_overflow=5    # Reduce from default 10
)
```

### Connection Leaks

```python
# Always use context managers to ensure connections are returned to pool
with Session(engine) as session:
    # Do work
    pass  # Session automatically closed
```

## Best Practices

1. **Use connection pooling**: For production applications
2. **Set pool_pre_ping=True**: Verify connections before using
3. **Configure pool sizes**: Based on expected load
4. **Use environment variables**: For connection strings
5. **Enable WAL for SQLite**: Better concurrent access
6. **Use async for high concurrency**: When handling many requests
7. **Always close sessions**: Use context managers
8. **Monitor connections**: Track pool usage
9. **Separate read/write**: Use replicas for scaling
10. **Test connection limits**: Ensure pool handles peak load
