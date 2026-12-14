
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGODB_URI = os.getenv(
    "MONGODB_URI",
    "mongodb://localhost:27017"
)

DATABASE_NAME = os.getenv(
    "MONGODB_DATABASE",
    "mongodb_ai_assistant"
)

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=5000
)

db = client[DATABASE_NAME]


def check_connection():
    try:
        client.admin.command("ping")
        return True
    except Exception as error:
        print(f"MongoDB connection failed: {error}")
        return False
