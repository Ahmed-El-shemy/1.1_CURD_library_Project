from app.repository_layer.mongo_repo.author_repo import AuthorRepository
from app.services_layer.commands.author_commands import CreateAuthorCommand, UpdateAuthorCommand, DeleteAuthorCommand  # import من الملف المنفصل

repo = AuthorRepository()

class AuthorService:
    def create(self, command: CreateAuthorCommand) -> dict:
        data = {"name": command.name}
        return repo.create(data)

    def read(self, author_id: str) -> dict:
        author = repo.read(author_id)
        if not author:
            raise ValueError("Author not found!")
        return author

    def update(self, author_id: str, command: UpdateAuthorCommand) -> dict:
        update_data = {}
        if command.name is not None:
            update_data["name"] = command.name
        updated = repo.update(author_id, update_data)
        if not updated:
            raise ValueError("Update failed!")
        return updated

    def delete(self, command: DeleteAuthorCommand) -> bool:
        return repo.delete(command.author_id)

    def list_all(self) -> list:
        return repo.list_all()