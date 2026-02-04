import requests

API_URL = "http://127.0.0.1:8000"

def auth_header(token):
    return {"Authorization": f"Bearer {token}"}

# ---------- AUTH ----------
def login(username, password):
    return requests.post(
        f"{API_URL}/auth/login",
        params={"username": username, "password": password}
    )

def register_admin(username, password):
    return requests.post(
        f"{API_URL}/auth/register-admin",
        params={"username": username, "password": password}
    )

def get_me(token):
    return requests.get(
        f"{API_URL}/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )



# ---------- ADMIN ----------
def create_lecturer(token, username, password):
    return requests.post(
        f"{API_URL}/admin/create-lecturer",
        params={"username": username, "password": password},
        headers=auth_header(token)
    )

def create_class(token, data):
    return requests.post(
        f"{API_URL}/admin/create-class",
        params=data,
        headers=auth_header(token)
    )

def add_student(token, name, student_id):
    return requests.post(
        f"{API_URL}/admin/add-student",
        params={"name": name, "student_id": student_id},
        headers=auth_header(token)
    )

# ---------- LECTURER ----------
def register_face(token, student_id, image):
    return requests.post(
        f"{API_URL}/lecturer/register-face/{student_id}",
        files={"file": image},
        headers=auth_header(token)
    )

def view_attendance(token, class_code):
    return requests.get(
        f"{API_URL}/lecturer/attendance/{class_code}",
        headers=auth_header(token)
    )

# ---------- STUDENT ----------
def check_in(student_id, class_code, image):
    return requests.post(
        f"{API_URL}/student/check-in",
        params={"student_id": student_id, "class_code": class_code},
        files={"file": image}
    )

# ---------- EXPORT ----------
def get_attendance_summary(token, class_code):
    return requests.get(
        f"{API_URL}/export/summary/{class_code}",
        headers={"Authorization": f"Bearer {token}"}
    )


def export_attendance(token, class_code, from_date, to_date):
    return requests.get(
        f"{API_URL}/export/attendance",
        params={
            "class_code": class_code,
            "from_date": from_date,
            "to_date": to_date
        },
        headers={"Authorization": f"Bearer {token}"}
    )

