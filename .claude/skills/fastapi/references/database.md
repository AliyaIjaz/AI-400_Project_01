# FastAPI Database Integration

## SQLAlchemy Setup

### Installation

```bash
uv add sqlalchemy
```

### Database Configuration

**database.py:**
```python
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLite
SQLALCHEMY_DATABASE_URL = "sqlite:///./app.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# PostgreSQL
# SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/dbname"
# engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### Models

**models.py:**
```python
from sqlalchemy import Boolean, Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    items = relationship("Item", back_populates="owner")

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="items")
```

### Schemas

**schemas.py:**
```python
from pydantic import BaseModel
from datetime import datetime

class ItemBase(BaseModel):
    title: str
    description: str | None = None

class ItemCreate(ItemBase):
    pass

class Item(ItemBase):
    id: int
    owner_id: int

    class Config:
        from_attributes = True

class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    items: list[Item] = []

    class Config:
        from_attributes = True
```

### CRUD Operations

**main.py:**
```python
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Create
@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_password = user.password + "_hashed"  # Use proper hashing
    db_user = models.User(email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Read (list)
@app.get("/users/", response_model=list[schemas.User])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = db.query(models.User).offset(skip).limit(limit).all()
    return users

# Read (single)
@app.get("/users/{user_id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Update
@app.put("/users/{user_id}", response_model=schemas.User)
def update_user(user_id: int, user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")

    db_user.email = user.email
    db.commit()
    db.refresh(db_user)
    return db_user

# Delete
@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(db_user)
    db.commit()
    return {"message": "User deleted"}
```

## MongoDB Integration

### Installation

```bash
uv add motor pymongo
```

### Configuration

```python
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import MongoClient

MONGODB_URL = "mongodb://localhost:27017"
DATABASE_NAME = "myapp"

# Async client
client = AsyncIOMotorClient(MONGODB_URL)
database = client[DATABASE_NAME]

def get_database():
    return database
```

### Usage

```python
from fastapi import FastAPI, Depends
from bson import ObjectId

app = FastAPI()

@app.get("/items/")
async def list_items(db = Depends(get_database)):
    items = await db["items"].find().to_list(100)
    return items

@app.post("/items/")
async def create_item(item: dict, db = Depends(get_database)):
    result = await db["items"].insert_one(item)
    item["_id"] = str(result.inserted_id)
    return item

@app.get("/items/{item_id}")
async def get_item(item_id: str, db = Depends(get_database)):
    item = await db["items"].find_one({"_id": ObjectId(item_id)})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    item["_id"] = str(item["_id"])
    return item
```

## Alembic Migrations

### Installation

```bash
uv add alembic
```

### Initialize

```bash
uv run alembic init alembic
```

### Configure

**alembic/env.py:**
```python
from app.database import Base
from app import models  # Import all models

target_metadata = Base.metadata
```

**alembic.ini:**
```ini
sqlalchemy.url = sqlite:///./app.db
```

### Create Migration

```bash
uv run alembic revision --autogenerate -m "Create users table"
```

### Apply Migration

```bash
uv run alembic upgrade head
```

### Rollback

```bash
uv run alembic downgrade -1
```

## Best Practices

1. **Always use dependency injection** for database sessions
2. **Use Pydantic models** for validation, SQLAlchemy models for database
3. **Handle transactions** properly with commit/rollback
4. **Index frequently queried fields** for performance
5. **Use migrations** (Alembic) instead of `create_all()` in production
6. **Close connections** properly (dependency injection handles this)
7. **Use async** database drivers for better performance when needed
