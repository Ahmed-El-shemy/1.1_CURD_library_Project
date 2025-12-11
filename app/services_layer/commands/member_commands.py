from pydantic import BaseModel
from typing import Optional

class CreateMemberCommand(BaseModel):
    name: str

class UpdateMemberCommand(BaseModel):
    name: Optional[str] = None

class DeleteMemberCommand(BaseModel):
    member_id: str