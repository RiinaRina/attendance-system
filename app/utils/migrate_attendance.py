from app.database import attendance_col, students_col
from datetime import datetime

def migrate_attendance_add_name():
    records = attendance_col.find({
        "student_name": {"$exists": False}
    })

    count = 0

    for r in records:
        student = students_col.find_one({"student_id": r["student_id"]})

        update_data = {
            "status": r.get("status", "present")
        }

        # thêm họ tên nếu có
        if student and "name" in student:
            update_data["student_name"] = student["name"]
        else:
            update_data["student_name"] = ""

        # nếu chưa có giờ check-in thì set mặc định
        if "check_in_time" not in r:
            update_data["check_in_time"] = ""

        attendance_col.update_one(
            {"_id": r["_id"]},
            {"$set": update_data}
        )

        count += 1

    print(f" Đã cập nhật {count} bản ghi attendance")
