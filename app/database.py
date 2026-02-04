from pymongo import MongoClient
from app.config import MONGO_URI, DB_NAME

client = MongoClient(MONGO_URI)
db = client[DB_NAME]


users_col = db["users"]
classes_col = db["classes"]
students_col = db["students"]
attendance_col = db["attendance"]
