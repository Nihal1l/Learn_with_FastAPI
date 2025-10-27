from pydantic import BaseModel, Field
from typing import List, Union
from enum import Enum
# from app.schemas import Roles

class Roles(str, Enum):
    admin = "admin"
    user = "user"
# Define Item classes first
class ItemBase(BaseModel):
    id: int
    title: str
    description: str | None = None

class ItemCreate(ItemBase):
    pass

class Item(ItemBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True

# Now define User classes
class UserBase(BaseModel):
    id: int
    username: str
    is_active: bool
    email: str 
    role: Roles = "user"

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool 
    token: str
    items: list[Item] = []  # ✅ Now Item is already defined

    class Config:
        orm_mode = True