from http.client import HTTPException
from fastapi import APIRouter, UploadFile
from datetime import date
from app.database import students_col, attendance_col
from app.services.face_service import extract_embedding
from app.utils.face_utils import cosine_similarity
from app.config import FACE_SIMILARITY_THRESHOLD
from datetime import datetime

router = APIRouter()

@router.post("/check-in")
async def check_in(student_id: str, class_code: str, file: UploadFile):
    today = date.today().isoformat()

    if attendance_col.find_one({
        "student_id": student_id,
        "class_code": class_code,
        "date": today
    }):
        return {"error": "Bạn đã điểm danh hôm nay"}

    student = students_col.find_one({"student_id": student_id})
    if not student:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên")

    if not student or not student["embedding"]:
        return {"error": "Chưa đăng ký khuôn mặt"}

    emb = extract_embedding(await file.read())
    score = cosine_similarity(student["embedding"], emb)

    if score < FACE_SIMILARITY_THRESHOLD:
        return {"error": "Khuôn mặt không khớp"}

    attendance_col.insert_one({
        "student_id": student_id,
        "student_name": student.get("name", ""),
        "class_code": class_code,
        "date": today,
        "checkin_time": datetime.now().strftime("%H:%M:%S"),
        "status": "present"
})

    return {"msg": "Điểm danh thành công"}
