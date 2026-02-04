from fastapi import APIRouter, UploadFile, Depends, HTTPException, File
from app.database import students_col, attendance_col
from app.services.face_service import extract_embedding
from app.utils.auth_guard import require_role

router = APIRouter()

@router.post("/register-face/{student_id}")
async def register_face(
    student_id: str,
    file: UploadFile = File(...),
    user=Depends(require_role("lecturer"))
):
    image_bytes = await file.read()
    embedding = extract_embedding(image_bytes)

    if embedding is None:
        raise HTTPException(
            status_code=400,
            detail="Không nhận diện được khuôn mặt. Vui lòng chụp lại rõ hơn."
        )

    result = students_col.update_one(
        {"student_id": student_id},
        {"$set": {"embedding": embedding}}
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên"
        )

    return {"msg": "Đã ghi khuôn mặt"}


@router.get("/attendance/{class_code}")
def view_attendance(
    class_code: str,
    user=Depends(require_role("lecturer"))
):
    data = list(attendance_col.find(
        {"class_code": class_code},
        {"_id": 0}
    ))
    return data
