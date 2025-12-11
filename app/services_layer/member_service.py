from app.repository_layer.mongo_repo.member_repo import MemberRepository
from app.services_layer.commands.member_commands import CreateMemberCommand, UpdateMemberCommand, DeleteMemberCommand 
repo = MemberRepository()

class MemberService:
    def create(self, command: CreateMemberCommand) -> dict:
        data = {"name": command.name}
        return repo.create(data)

    def read(self, member_id: str) -> dict:
        member = repo.read(member_id)
        if not member:
            raise ValueError("Member not found!")
        return member

    def update(self, member_id: str, command: UpdateMemberCommand) -> dict:
        update_data = {}
        if command.name is not None:
            update_data["name"] = command.name
        updated = repo.update(member_id, update_data)
        if not updated:
            raise ValueError("Update failed!")
        return updated

    def delete(self, command: DeleteMemberCommand) -> bool:
        return repo.delete(command.member_id)

    def list_all(self) -> list:
        return repo.list_all()