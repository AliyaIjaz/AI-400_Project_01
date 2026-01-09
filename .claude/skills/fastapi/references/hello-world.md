# FastAPI Hello World Guide

## Basic Application Structure

A minimal FastAPI application requires:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}
```

Run with:
```bash
uv run uvicorn main:app --reload
```

## Path Parameters

```python
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}
```

FastAPI automatically validates `item_id` is an integer.

## Query Parameters

```python
@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None, limit: int = 10):
    result = {"item_id": item_id}
    if q:
        result["q"] = q
    return result
```

Access: `/items/5?q=search&limit=20`

## Request Body with Pydantic

```python
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

@app.post("/items/")
async def create_item(item: Item):
    return item
```

FastAPI automatically validates the request body against the Pydantic model.

## Response Models

```python
@app.post("/items/", response_model=Item)
async def create_item(item: Item):
    return item
```

Guarantees response matches the `Item` schema.

## Async vs Sync

Use `async def` when:
- Performing I/O operations (database, external APIs)
- Using async libraries

Use `def` when:
- Performing CPU-bound operations
- Using sync libraries

```python
# Async endpoint (recommended for I/O)
@app.get("/async")
async def async_endpoint():
    return {"message": "async"}

# Sync endpoint (for CPU-bound work)
@app.get("/sync")
def sync_endpoint():
    return {"message": "sync"}
```

## Interactive API Documentation

FastAPI automatically generates:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
- OpenAPI schema: `http://127.0.0.1:8000/openapi.json`

## Common Patterns

### Multiple Response Models

```python
from fastapi import status

@app.post("/items/", status_code=status.HTTP_201_CREATED)
async def create_item(item: Item):
    return item
```

### Error Handling

```python
from fastapi import HTTPException

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]
```

### File Uploads

```python
from fastapi import File, UploadFile

@app.post("/uploadfile/")
async def create_upload_file(file: UploadFile):
    return {"filename": file.filename}
```

## Application Configuration

```python
app = FastAPI(
    title="My API",
    description="API description",
    version="1.0.0",
    openapi_url="/api/v1/openapi.json",
    docs_url="/api/v1/docs"
)
```
