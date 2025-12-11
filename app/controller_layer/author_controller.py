from fastapi import APIRouter, HTTPException
from typing import Optional
from app.services_layer.author_service import AuthorService
from app.services_layer.commands.author_commands import CreateAuthorCommand, UpdateAuthorCommand


router = APIRouter(prefix="/authors", tags=["Authors"])  # قسم "Authors"
author_service = AuthorService()

@router.post("/", response_model=dict)
def create_author(command: CreateAuthorCommand):
    try:
        author = author_service.create(command)
        return {"message": "Added successfully!", "author": author}
    except Exception as e:
        raise HTTPException(400, str(e))

@router.get("/{author_id}", response_model=dict)
def read_author(author_id: str):
    try:
        author = author_service.read(author_id)
        return {"author": author}
    except ValueError as e:
        raise HTTPException(404, str(e))

@router.put("/{author_id}", response_model=dict)
def update_author(author_id: str, command: UpdateAuthorCommand):
    try:
        updated = author_service.update(author_id, command)
        return {"message": "Updated successfully!", "author": updated}
    except ValueError as e:
        raise HTTPException(404, str(e))

@router.delete("/{author_id}", response_model=dict)
def delete_author(author_id: str):
    if author_service.delete(author_id):
        return {"message": "Deleted successfully!"}
    raise HTTPException(404, "Author not found!")

@router.get("/", response_model=list)
def list_authors():
    return author_service.list_all()