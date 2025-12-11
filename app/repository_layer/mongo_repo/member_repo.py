from pymongo import MongoClient
from bson import ObjectId
from typing import List, Optional, Dict

client = MongoClient("mongodb://localhost:27017/")
db = client["library_db"]
members_collection = db["members"] 

class MemberRepository:
    def create(self, member_data: Dict) -> Dict:
        result = members_collection.insert_one(member_data)
        member_data["_id"] = str(result.inserted_id)
        return member_data

    def read(self, member_id: str) -> Optional[Dict]:
        try:
            member = members_collection.find_one({"_id": ObjectId(member_id)})
            if member:
                member["_id"] = str(member["_id"])
            return member
        except:
            return None

    def update(self, member_id: str, update_data: Dict) -> Optional[Dict]:
        try:
            result = members_collection.update_one({"_id": ObjectId(member_id)}, {"$set": update_data})
            if result.modified_count > 0:
                return self.read(member_id)
        except:
            pass
        return None

    def delete(self, member_id: str) -> bool:
        try:
            result = members_collection.delete_one({"_id": ObjectId(member_id)})
            return result.deleted_count > 0
        except:
            return False

    def list_all(self) -> List[Dict]:
        members = list(members_collection.find({}))
        for member in members:
            member["_id"] = str(member["_id"])
        return members