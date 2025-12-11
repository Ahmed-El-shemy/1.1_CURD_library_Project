from pydantic import BaseModel
from typing import Optional

class CreateBookCommand(BaseModel):
    title: str
    author: str
    isbn: str

class UpdateBookCommand(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    isbn: Optional[str] = None

class DeleteBookCommand(BaseModel):
    book_id: str 