from app.database import users_col
from app.utils.password import hash_password

def create_user(username, password, role):
    users_col.insert_one({
        "username": username,
        "password": hash_password(password),
        "role": role
    })
