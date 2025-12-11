from fastapi import APIRouter, HTTPException
from typing import Optional
from app.services_layer.book_service import BookService
from app.services_layer.commands.book_commands import CreateBookCommand

router = APIRouter(prefix="/books" , tags=["Books"])
book_service = BookService()

@router.post("/", response_model=dict)
def create_book(command: CreateBookCommand):
    try:
        book = book_service.create(command)
        return {"message": "Added successfully!", "book": book}
    except Exception as e:
        raise HTTPException(400, str(e))

@router.get("/{book_id}", response_model=dict)
def read_book(book_id: str):
    try:
        book = book_service.read(book_id)
        return {"book": book}
    except ValueError as e:
        raise HTTPException(404, str(e))

@router.put("/{book_id}", response_model=dict)
def update_book(book_id: str, title: Optional[str] = None, author: Optional[str] = None, isbn: Optional[str] = None):
    try:
        updated = book_service.update(book_id, title, author, isbn)
        return {"message": "Updated successfully!", "book": updated}
    except ValueError as e:
        raise HTTPException(404, str(e))

@router.delete("/{book_id}", response_model=dict)
def delete_book(book_id: str):
    if book_service.delete(book_id):
        return {"message": "Deleted successfully!"}
    raise HTTPException(404, "Book not found!")

@router.get("/", response_model=list)
def list_books():
    return book_service.list_all()