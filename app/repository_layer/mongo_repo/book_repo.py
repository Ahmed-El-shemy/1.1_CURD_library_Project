from pymongo import MongoClient
from bson import ObjectId
from typing import List, Optional, Dict

client = MongoClient("mongodb://localhost:27017/")
db = client["library_db"]  
books_collection = db["books"] 

class BookRepository:
    def create(self, book_data: Dict) -> Dict:
        result = books_collection.insert_one(book_data)
        book_data["_id"] = str(result.inserted_id)  
        return book_data

    def read(self, book_id: str) -> Optional[Dict]:
        try:
            book = books_collection.find_one({"_id": ObjectId(book_id)})
            if book:
                book["_id"] = str(book["_id"])
            return book
        except:
            return None

    def update(self, book_id: str, update_data: Dict) -> Optional[Dict]:
        try:
            result = books_collection.update_one({"_id": ObjectId(book_id)}, {"$set": update_data})
            if result.modified_count > 0:
                return self.read(book_id)
        except:
            pass
        return None

    def delete(self, book_id: str) -> bool:
        try:
            result = books_collection.delete_one({"_id": ObjectId(book_id)})
            return result.deleted_count > 0
        except:
            return False

    def list_all(self) -> List[Dict]:
        books = list(books_collection.find({}))
        for book in books:
            book["_id"] = str(book["_id"])
        return books  