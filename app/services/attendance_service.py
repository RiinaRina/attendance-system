from datetime import datetime
from app.database import attendance_col
from app.models.attendance import attendance_model


# ================== GHI ĐIỂM DANH ==================
def mark_attendance(student_id, class_code, student_name=""):
    today = datetime.now().date().isoformat()
    now_time = datetime.now().strftime("%H:%M:%S")

    attendance_col.insert_one({
        "student_id": student_id,
        "student_name": student_name,
        "class_code": class_code,
        "date": today,
        "checkin_time": now_time,
        "status": "present"
    })


# ================== EXPORT ATTENDANCE ==================
def get_attendance_for_export(class_code: str, from_date=None, to_date=None):
    query = {"class_code": class_code}

    if from_date or to_date:
        date_filter = {}
        if from_date:
            date_filter["$gte"] = from_date
        if to_date:
            date_filter["$lte"] = to_date
        query["date"] = date_filter

    records = attendance_col.find(query) 
    return [attendance_model(r) for r in records]


# ================== SUMMARY BY STUDENT ==================
def summary_by_student(class_code: str):
    records = list(attendance_col.find({"class_code": class_code}))

    if not records:
        return []

    # Tổng số buổi = số ngày khác nhau
    all_dates = set(r.get("date") for r in records if r.get("date"))
    total_sessions = len(all_dates)

    summary = {}

    for r in records:
        sid = r.get("student_id")
        if not sid:
            continue

        if sid not in summary:
            summary[sid] = {
                "student_id": sid,
                "student_name": r.get("student_name", ""),
                "present": 0,
                "total_sessions": total_sessions
            }

        if r.get("status") == "present":
            summary[sid]["present"] += 1

    # Tính %
    result = []
    for s in summary.values():
        percent = round(
            (s["present"] / s["total_sessions"]) * 100, 2
        ) if s["total_sessions"] > 0 else 0

        s["attendance_percent"] = percent
        result.append(s)

    return result
