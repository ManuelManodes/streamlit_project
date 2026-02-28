import os
from pymongo import MongoClient
from dotenv import load_dotenv
from src.ports.output.user_repository_port import UserRepositoryPort

load_dotenv()


class MongoUserRepo(UserRepositoryPort):
    def __init__(self):
        uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
        db_name = os.getenv("DB_NAME", "auto_app")
        self._client = MongoClient(uri)
        self._collection = self._client[db_name]["users"]

    def get_by_username(self, username: str) -> dict | None:
        return self._collection.find_one({"username": username}, {"_id": 0})
