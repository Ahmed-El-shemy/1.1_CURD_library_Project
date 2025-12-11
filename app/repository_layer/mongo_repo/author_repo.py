from pymongo import MongoClient
from bson import ObjectId
from typing import List, Optional, Dict

client = MongoClient("mongodb://localhost:27017/")
db = client["library_db"]
authors_collection = db["authors"]  

class AuthorRepository:
    def create(self, author_data: Dict) -> Dict:
        result = authors_collection.insert_one(author_data)
        author_data["_id"] = str(result.inserted_id)
        return author_data

    def read(self, author_id: str) -> Optional[Dict]:
        try:
            author = authors_collection.find_one({"_id": ObjectId(author_id)})
            if author:
                author["_id"] = str(author["_id"])
            return author
        except:
            return None

    def update(self, author_id: str, update_data: Dict) -> Optional[Dict]:
        try:
            result = authors_collection.update_one({"_id": ObjectId(author_id)}, {"$set": update_data})
            if result.modified_count > 0:
                return self.read(author_id)
        except:
            pass
        return None

    def delete(self, author_id: str) -> bool:
        try:
            result = authors_collection.delete_one({"_id": ObjectId(author_id)})
            return result.deleted_count > 0
        except:
            return False

    def list_all(self) -> List[Dict]:
        authors = list(authors_collection.find({}))
        for author in authors:
            author["_id"] = str(author["_id"])
        return authors