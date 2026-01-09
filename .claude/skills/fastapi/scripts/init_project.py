#!/usr/bin/env python3
"""
Initialize a new FastAPI project using uv.

Usage:
    python init_project.py <project_name> [--template basic|crud|production]
"""

import argparse
import subprocess
import sys
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run a shell command and return the result."""
    result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        sys.exit(1)
    return result.stdout

def init_basic_project(project_name, project_path):
    """Initialize a basic FastAPI project."""
    print(f"🚀 Creating basic FastAPI project: {project_name}")

    # Initialize uv project
    run_command(f"uv init {project_name}", cwd=project_path.parent)

    # Add FastAPI and uvicorn dependencies
    run_command("uv add fastapi uvicorn[standard]", cwd=project_path)

    # Create main.py
    main_py = project_path / "main.py"
    main_py.write_text("""from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}
""")

    # Create README
    readme = project_path / "README.md"
    readme.write_text(f"""# {project_name}

A basic FastAPI application.

## Setup

```bash
cd {project_name}
uv sync
```

## Run

```bash
uv run uvicorn main:app --reload
```

Visit http://127.0.0.1:8000 to see the API.
Visit http://127.0.0.1:8000/docs for interactive API documentation.
""")

    print(f"✅ Basic project created at {project_path}")
    print(f"   Run: cd {project_name} && uv run uvicorn main:app --reload")

def init_crud_project(project_name, project_path):
    """Initialize a CRUD FastAPI project with database."""
    print(f"🚀 Creating CRUD FastAPI project: {project_name}")

    # Initialize uv project
    run_command(f"uv init {project_name}", cwd=project_path.parent)

    # Add dependencies
    run_command("uv add fastapi uvicorn[standard] sqlalchemy pydantic-settings", cwd=project_path)

    # Create directory structure
    (project_path / "app").mkdir(exist_ok=True)
    (project_path / "app" / "__init__.py").touch()

    # Create database.py
    (project_path / "app" / "database.py").write_text("""from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
""")

    # Create models.py
    (project_path / "app" / "models.py").write_text("""from sqlalchemy import Boolean, Column, Integer, String
from .database import Base

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, nullable=True)
    price = Column(Integer)
    is_available = Column(Boolean, default=True)
""")

    # Create schemas.py
    (project_path / "app" / "schemas.py").write_text("""from pydantic import BaseModel

class ItemBase(BaseModel):
    name: str
    description: str | None = None
    price: int
    is_available: bool = True

class ItemCreate(ItemBase):
    pass

class Item(ItemBase):
    id: int

    class Config:
        from_attributes = True
""")

    # Create main.py
    (project_path / "main.py").write_text("""from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="CRUD API")

@app.post("/items/", response_model=schemas.Item)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = models.Item(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.get("/items/", response_model=list[schemas.Item])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = db.query(models.Item).offset(skip).limit(limit).all()
    return items

@app.get("/items/{item_id}", response_model=schemas.Item)
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.put("/items/{item_id}", response_model=schemas.Item)
def update_item(item_id: int, item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    for key, value in item.model_dump().items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    db_item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(db_item)
    db.commit()
    return {"message": "Item deleted"}
""")

    # Create README
    (project_path / "README.md").write_text(f"""# {project_name}

A CRUD FastAPI application with SQLite database.

## Setup

```bash
cd {project_name}
uv sync
```

## Run

```bash
uv run uvicorn main:app --reload
```

Visit http://127.0.0.1:8000/docs for interactive API documentation.

## API Endpoints

- POST /items/ - Create an item
- GET /items/ - List all items
- GET /items/{{item_id}} - Get a specific item
- PUT /items/{{item_id}} - Update an item
- DELETE /items/{{item_id}} - Delete an item
""")

    print(f"✅ CRUD project created at {project_path}")
    print(f"   Run: cd {project_name} && uv run uvicorn main:app --reload")

def init_production_project(project_name, project_path):
    """Initialize a production-ready FastAPI project."""
    print(f"🚀 Creating production FastAPI project: {project_name}")

    # Initialize uv project
    run_command(f"uv init {project_name}", cwd=project_path.parent)

    # Add dependencies
    run_command("uv add fastapi uvicorn[standard] sqlalchemy pydantic-settings python-jose[cryptography] passlib[bcrypt] python-multipart", cwd=project_path)
    run_command("uv add --dev pytest pytest-cov httpx", cwd=project_path)

    # Create directory structure
    (project_path / "app").mkdir(exist_ok=True)
    (project_path / "app" / "__init__.py").touch()
    (project_path / "app" / "api").mkdir(exist_ok=True)
    (project_path / "app" / "api" / "__init__.py").touch()
    (project_path / "app" / "core").mkdir(exist_ok=True)
    (project_path / "app" / "core" / "__init__.py").touch()
    (project_path / "tests").mkdir(exist_ok=True)
    (project_path / "tests" / "__init__.py").touch()

    # Create config
    (project_path / "app" / "core" / "config.py").write_text("""from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "FastAPI Production"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DATABASE_URL: str = "sqlite:///./app.db"

    class Config:
        case_sensitive = True

settings = Settings()
""")

    # Create security
    (project_path / "app" / "core" / "security.py").write_text("""from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from .config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt
""")

    # Create database
    (project_path / "app" / "database.py").write_text("""from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .core.config import settings

engine = create_engine(
    settings.DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
""")

    # Create main.py
    (project_path / "main.py").write_text("""from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

@app.get("/")
async def root():
    return {
        "message": "Welcome to the API",
        "version": settings.VERSION,
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
""")

    # Create Dockerfile
    (project_path / "Dockerfile").write_text("""FROM python:3.11-slim

WORKDIR /app

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Copy project files
COPY pyproject.toml uv.lock ./
COPY . .

# Install dependencies
RUN uv sync --frozen

# Expose port
EXPOSE 8000

# Run the application
CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
""")

    # Create .dockerignore
    (project_path / ".dockerignore").write_text("""__pycache__
*.pyc
*.pyo
*.pyd
.Python
.env
.venv
venv/
.git
.pytest_cache
*.db
""")

    # Create pytest.ini
    (project_path / "pytest.ini").write_text("""[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
""")

    # Create example test
    (project_path / "tests" / "test_main.py").write_text("""from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
""")

    # Create README
    (project_path / "README.md").write_text(f"""# {project_name}

A production-ready FastAPI application with authentication, testing, and Docker support.

## Features

- 🔐 JWT Authentication
- 🗄️ SQLAlchemy ORM with SQLite
- ✅ Pytest testing suite
- 🐳 Docker containerization
- 📝 Auto-generated API documentation
- ⚙️ Environment-based configuration

## Setup

```bash
cd {project_name}
uv sync
```

## Run Locally

```bash
uv run uvicorn main:app --reload
```

Visit http://127.0.0.1:8000/docs for interactive API documentation.

## Run Tests

```bash
uv run pytest
uv run pytest --cov=app tests/
```

## Run with Docker

```bash
docker build -t {project_name} .
docker run -p 8000:8000 {project_name}
```

## Project Structure

```
{project_name}/
├── app/
│   ├── api/          # API routes
│   ├── core/         # Config and security
│   ├── database.py   # Database setup
│   └── __init__.py
├── tests/            # Test files
├── main.py           # Application entry point
├── Dockerfile        # Docker configuration
└── pyproject.toml    # Dependencies
```
""")

    print(f"✅ Production project created at {project_path}")
    print(f"   Run: cd {project_name} && uv run uvicorn main:app --reload")

def main():
    parser = argparse.ArgumentParser(description="Initialize a new FastAPI project")
    parser.add_argument("project_name", help="Name of the project")
    parser.add_argument(
        "--template",
        choices=["basic", "crud", "production"],
        default="basic",
        help="Project template to use (default: basic)"
    )
    parser.add_argument(
        "--path",
        default=".",
        help="Directory where the project will be created (default: current directory)"
    )

    args = parser.parse_args()

    project_path = Path(args.path) / args.project_name

    if project_path.exists():
        print(f"Error: Directory {project_path} already exists")
        sys.exit(1)

    if args.template == "basic":
        init_basic_project(args.project_name, project_path)
    elif args.template == "crud":
        init_crud_project(args.project_name, project_path)
    elif args.template == "production":
        init_production_project(args.project_name, project_path)

if __name__ == "__main__":
    main()
