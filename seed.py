"""
seed.py — Ejecutar UNA SOLA VEZ para crear los usuarios iniciales en MongoDB.
Uso: python seed.py
"""
import os
import bcrypt
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME   = os.getenv("DB_NAME", "auto_app")

USUARIOS_INICIALES = [
    {"username": "admin", "password": "admin123", "rol": "admin"},
    {"username": "juan",  "password": "juan123",  "rol": "editor"},
    {"username": "maria", "password": "maria123", "rol": "viewer"},
]

client = MongoClient(MONGO_URI)
collection = client[DB_NAME]["users"]

for u in USUARIOS_INICIALES:
    if collection.find_one({"username": u["username"]}):
        print(f"⚠️  Usuario '{u['username']}' ya existe. Omitido.")
        continue

    hashed = bcrypt.hashpw(u["password"].encode("utf-8"), bcrypt.gensalt())
    collection.insert_one({
        "username": u["username"],
        "hashed_password": hashed,
        "rol": u["rol"],
    })
    print(f"✅  Usuario '{u['username']}' creado con rol '{u['rol']}'.")

print("\n🎉 Seed completado.")
