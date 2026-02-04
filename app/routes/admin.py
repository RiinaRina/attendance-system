from fastapi import APIRouter, Depends
from app.services.auth_service import create_user
from app.database import classes_col, students_col
from app.utils.auth_guard import require_role

router = APIRouter()

@router.post("/create-lecturer")
def create_lecturer(
    username: str,
    password: str,
    user=Depends(require_role("admin"))
):
    create_user(username, password, "lecturer")
    return {"msg": "Tạo giảng viên thành công"}

@router.post("/create-class")
def create_class(
    subject_code: str,
    class_code: str,
    room: str,
    time: str,
    lecturer_id: str,
    user=Depends(require_role("admin"))
):
    classes_col.insert_one({
        "subject_code": subject_code,
        "class_code": class_code,
        "room": room,
        "time": time,
        "lecturer_id": lecturer_id
    })
    return {"msg": "Tạo lớp thành công"}

@router.post("/add-student")
def add_student(
    name: str,
    student_id: str,
    user=Depends(require_role("admin"))
):
    students_col.insert_one({
        "name": name,
        "student_id": student_id,
        "embedding": None
    })
    return {"msg": "Thêm sinh viên thành công"}
