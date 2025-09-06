import os
from pymongo import MongoClient

def get_db():
    uri = os.getenv("MONGODB_URI", "mongodb://mongo:27017")
    client = MongoClient(uri)
    db = client["biblioteca"]
    return db
