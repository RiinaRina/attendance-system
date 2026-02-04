def attendance_model(at):
    return {
        "student_id": at.get("student_id", ""),
        "student_name": at.get("student_name", ""),
        "class_code": at.get("class_code", ""),
        "date": str(at.get("date", "")),
        "checkin_time": at.get("checkin_time", ""),
        "status": at.get("status", "")
    }
