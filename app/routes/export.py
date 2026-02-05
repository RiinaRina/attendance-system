from fastapi import APIRouter, Depends, Query, HTTPException
from fastapi.responses import StreamingResponse
import csv, io
import pandas as pd

from app.services.attendance_service import get_attendance_for_export
from app.utils.auth_guard import get_current_user
from app.services.attendance_service import summary_by_student
from io import BytesIO

router = APIRouter()

@router.get("/attendance")
def export_attendance(
    class_code: str = Query(...),
    from_date: str = Query(None),
    to_date: str = Query(None),
    user=Depends(get_current_user)
):
    if user["role"] not in ["admin", "lecturer"]:
        raise HTTPException(status_code=403, detail="Forbidden")

    records = get_attendance_for_export(
        class_code=class_code,
        from_date=from_date,
        to_date=to_date
    )

    output = io.StringIO()
    output.write('\ufeff')
    writer = csv.writer(output)

    writer.writerow([
        "MSSV",
        "Họ tên",
        "Mã lớp",
        "Ngày",
        "Giờ check-in",
        "Trạng thái"
    ])

    for r in records:
        writer.writerow([
            r.get("student_id", ""),
            r.get("student_name", ""),
            r.get("class_code", ""),
            str(r.get("date", "")),
            r.get("checkin_time", ""),
            r.get("status", "")
        ])

    output.seek(0)
    csv_content = output.getvalue().encode("utf-8")

    return StreamingResponse(
        io.BytesIO(csv_content),
        media_type="text/csv",
        headers={
            "Content-Disposition": f"attachment; filename=attendance_{class_code}.csv"
        }
    )


@router.get("/summary/{class_code}")
def attendance_summary(
    class_code: str,
    user=Depends(get_current_user)
):
    if user["role"] not in ["admin", "lecturer"]:
        raise HTTPException(status_code=403)

    return summary_by_student(class_code)


@router.get("/summary/excel/{class_code}")
def export_summary_excel(
    class_code: str,
    user=Depends(get_current_user)
):
    data = summary_by_student(class_code)
    df = pd.DataFrame(data)

    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="xlsxwriter") as writer:
        df.to_excel(writer, index=False, sheet_name="Chuyên cần")

    buffer.seek(0)
    return StreamingResponse(
        buffer,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename=attendance_{class_code}.xlsx"}
    )