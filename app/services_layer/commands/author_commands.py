from pydantic import BaseModel
from typing import Optional

class CreateAuthorCommand(BaseModel):
    name: str

class UpdateAuthorCommand(BaseModel):
    name: Optional[str] = None

class DeleteAuthorCommand(BaseModel):
    author_id: str