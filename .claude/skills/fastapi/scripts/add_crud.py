#!/usr/bin/env python3
"""
Generate CRUD endpoints for a new model in an existing FastAPI project.

Usage:
    python add_crud.py <model_name> --fields "field1:type1,field2:type2,..."

Example:
    python add_crud.py User --fields "name:str,email:str,age:int,is_active:bool"
"""

import argparse
import sys
from pathlib import Path

PYTHON_TYPE_MAP = {
    "str": ("String", "str"),
    "int": ("Integer", "int"),
    "float": ("Float", "float"),
    "bool": ("Boolean", "bool"),
    "datetime": ("DateTime", "datetime"),
}

def parse_fields(fields_str):
    """Parse field string into list of (name, type) tuples."""
    fields = []
    for field in fields_str.split(","):
        field = field.strip()
        if ":" not in field:
            print(f"Error: Invalid field format '{field}'. Expected 'name:type'")
            sys.exit(1)
        name, field_type = field.split(":", 1)
        name = name.strip()
        field_type = field_type.strip()
        if field_type not in PYTHON_TYPE_MAP:
            print(f"Error: Unsupported type '{field_type}'. Supported: {', '.join(PYTHON_TYPE_MAP.keys())}")
            sys.exit(1)
        fields.append((name, field_type))
    return fields

def generate_model(model_name, fields):
    """Generate SQLAlchemy model code."""
    imports = set()
    columns = []

    for field_name, field_type in fields:
        sql_type, _ = PYTHON_TYPE_MAP[field_type]
        imports.add(sql_type)
        if field_type == "datetime":
            imports.add("DateTime")
        columns.append(f'    {field_name} = Column({sql_type})')

    # Integer is always needed for the ID column
    imports.add("Integer")
    import_str = ", ".join(sorted(imports))

    return f'''from sqlalchemy import Column, {import_str}
from .database import Base

class {model_name}(Base):
    __tablename__ = "{model_name.lower()}s"

    id = Column(Integer, primary_key=True, index=True)
{chr(10).join(columns)}
'''

def generate_schema(model_name, fields):
    """Generate Pydantic schema code."""
    schema_fields = []
    for field_name, field_type in fields:
        _, py_type = PYTHON_TYPE_MAP[field_type]
        schema_fields.append(f'    {field_name}: {py_type}')

    return f'''from pydantic import BaseModel

class {model_name}Base(BaseModel):
{chr(10).join(schema_fields)}

class {model_name}Create({model_name}Base):
    pass

class {model_name}(BaseModel):
    id: int
{chr(10).join(schema_fields)}

    class Config:
        from_attributes = True
'''

def generate_router(model_name, fields):
    """Generate FastAPI router code."""
    model_lower = model_name.lower()
    model_plural = f"{model_lower}s"

    return f'''from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import models, schemas
from app.database import get_db

router = APIRouter(
    prefix="/{model_plural}",
    tags=["{model_plural}"]
)

@router.post("/", response_model=schemas.{model_name})
def create_{model_lower}({model_lower}: schemas.{model_name}Create, db: Session = Depends(get_db)):
    db_{model_lower} = models.{model_name}(**{model_lower}.model_dump())
    db.add(db_{model_lower})
    db.commit()
    db.refresh(db_{model_lower})
    return db_{model_lower}

@router.get("/", response_model=List[schemas.{model_name}])
def read_{model_plural}(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    {model_plural} = db.query(models.{model_name}).offset(skip).limit(limit).all()
    return {model_plural}

@router.get("/{{id}}", response_model=schemas.{model_name})
def read_{model_lower}(id: int, db: Session = Depends(get_db)):
    {model_lower} = db.query(models.{model_name}).filter(models.{model_name}.id == id).first()
    if {model_lower} is None:
        raise HTTPException(status_code=404, detail="{model_name} not found")
    return {model_lower}

@router.put("/{{id}}", response_model=schemas.{model_name})
def update_{model_lower}(id: int, {model_lower}: schemas.{model_name}Create, db: Session = Depends(get_db)):
    db_{model_lower} = db.query(models.{model_name}).filter(models.{model_name}.id == id).first()
    if db_{model_lower} is None:
        raise HTTPException(status_code=404, detail="{model_name} not found")
    for key, value in {model_lower}.model_dump().items():
        setattr(db_{model_lower}, key, value)
    db.commit()
    db.refresh(db_{model_lower})
    return db_{model_lower}

@router.delete("/{{id}}")
def delete_{model_lower}(id: int, db: Session = Depends(get_db)):
    {model_lower} = db.query(models.{model_name}).filter(models.{model_name}.id == id).first()
    if {model_lower} is None:
        raise HTTPException(status_code=404, detail="{model_name} not found")
    db.delete({model_lower})
    db.commit()
    return {{"message": "{model_name} deleted successfully"}}
'''

def main():
    parser = argparse.ArgumentParser(description="Generate CRUD endpoints for a model")
    parser.add_argument("model_name", help="Name of the model (e.g., User, Product)")
    parser.add_argument("--fields", required=True, help="Comma-separated fields (e.g., 'name:str,age:int')")
    parser.add_argument("--output", default=".", help="Output directory (default: current directory)")

    args = parser.parse_args()

    model_name = args.model_name
    fields = parse_fields(args.fields)
    output_path = Path(args.output)

    # Generate files
    model_code = generate_model(model_name, fields)
    schema_code = generate_schema(model_name, fields)
    router_code = generate_router(model_name, fields)

    print(f"📝 Generated CRUD code for {model_name} model\n")
    print("=" * 60)
    print(f"Model (add to app/models.py or app/models/{model_name.lower()}.py):")
    print("=" * 60)
    print(model_code)
    print("\n" + "=" * 60)
    print(f"Schema (add to app/schemas.py or app/schemas/{model_name.lower()}.py):")
    print("=" * 60)
    print(schema_code)
    print("\n" + "=" * 60)
    print(f"Router (create as app/api/{model_name.lower()}.py):")
    print("=" * 60)
    print(router_code)
    print("\n" + "=" * 60)
    print("Next steps:")
    print("=" * 60)
    print(f"1. Add the model to app/models.py")
    print(f"2. Add the schema to app/schemas.py")
    print(f"3. Create app/api/{model_name.lower()}.py with the router code")
    print(f"4. Include the router in main.py:")
    print(f"   from app.api import {model_name.lower()}")
    print(f"   app.include_router({model_name.lower()}.router)")
    print(f"5. Run migrations or recreate tables to apply the new model")

if __name__ == "__main__":
    main()
