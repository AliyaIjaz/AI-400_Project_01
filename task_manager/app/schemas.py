from pydantic import BaseModel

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
