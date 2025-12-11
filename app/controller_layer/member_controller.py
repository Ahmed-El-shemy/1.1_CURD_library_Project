from fastapi import APIRouter, HTTPException
from typing import Optional
from app.services_layer.member_service import MemberService
from app.services_layer.commands.member_commands import CreateMemberCommand, UpdateMemberCommand

router = APIRouter(prefix="/members", tags=["Members"])  
member_service = MemberService()

@router.post("/", response_model=dict)
def create_member(command: CreateMemberCommand):
    try:
        member = member_service.create(command)
        return {"message": "Added successfully!", "member": member}
    except Exception as e:
        raise HTTPException(400, str(e))

@router.get("/{member_id}", response_model=dict)
def read_member(member_id: str):
    try:
        member = member_service.read(member_id)
        return {"member": member}
    except ValueError as e:
        raise HTTPException(404, str(e))

@router.put("/{member_id}", response_model=dict)
def update_member(member_id: str, command: UpdateMemberCommand):
    try:
        updated = member_service.update(member_id, command)
        return {"message": "Updated successfully!", "member": updated}
    except ValueError as e:
        raise HTTPException(404, str(e))

@router.delete("/{member_id}", response_model=dict)
def delete_member(member_id: str):
    if member_service.delete(member_id):
        return {"message": "Deleted successfully!"}
    raise HTTPException(404, "Member not found!")

@router.get("/", response_model=list)
def list_members():
    return member_service.list_all()