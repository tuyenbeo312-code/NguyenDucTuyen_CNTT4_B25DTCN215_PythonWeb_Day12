from pydantic import BaseModel
from typing import Optional


class AuthorNestedSchema(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True


class BookCreateSchema(BaseModel):
    title: str
    price: float
    author_id: int


class BookResponseSchema(BaseModel):
    id: int
    title: str
    price: float
    author_id: int
    author: Optional[AuthorNestedSchema] = None

    class Config:
        from_attributes = True
