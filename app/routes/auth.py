from fastapi import APIRouter, HTTPException, Depends
from app.database import users_col
from app.utils.jwt import create_token
from app.utils.password import hash_password, verify_password
from app.utils.auth_guard import get_current_user

router = APIRouter()

@router.post("/register-admin")
def register_admin(username: str, password: str):
    if users_col.find_one({"role": "admin"}):
        raise HTTPException(status_code=400, detail="Admin đã tồn tại")

    users_col.insert_one({
        "username": username,
        "password": hash_password(password),
        "role": "admin"
    })
    return {"msg": "Tạo admin thành công"}

@router.post("/login")
def login(username: str, password: str):
    user = users_col.find_one({"username": username})
    if not user or not verify_password(password, user["password"]):
        raise HTTPException(status_code=401, detail="Sai tài khoản hoặc mật khẩu")

    return {
        "access_token": create_token({
            "id": str(user["_id"]),
            "role": user["role"]
        })
    }
    
@router.get("/me")
def get_me(user=Depends(get_current_user)):
    return {
        "id": user["id"],
        "role": user["role"],
        "username": user["username"]
    }
