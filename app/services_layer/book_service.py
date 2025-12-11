from app.repository_layer.mongo_repo.book_repo import BookRepository
from app.services_layer.commands.book_commands import CreateBookCommand
from typing import Optional
repo = BookRepository()

class BookService:
    def create(self, command: CreateBookCommand) -> dict:
        data = {"title": command.title, "author": command.author, "isbn": command.isbn}
        return repo.create(data)

    def read(self, book_id: str) -> dict:
        book = repo.read(book_id)
        if not book:
            raise ValueError("Book not found!")
        return book

    def update(self, book_id: str, title: Optional[str] = None, author: Optional[str] = None, isbn: Optional[str] = None) -> dict:
        update_data = {}
        if title:
            update_data["title"] = title
        if author:
            update_data["author"] = author
        if isbn:
            update_data["isbn"] = isbn
        updated = repo.update(book_id, update_data)
        if not updated:
            raise ValueError("Update failed!")
        return updated

    def delete(self, book_id: str) -> bool:
        return repo.delete(book_id)

    def list_all(self) -> list:
        return repo.list_all()