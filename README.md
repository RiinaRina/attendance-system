#Face Attendance System
Hệ thống điểm danh sinh viên bằng **nhận diện khuôn mặt (AI Face Recognition)**, hỗ trợ giảng viên và quản trị viên theo dõi, thống kê và xuất dữ liệu chuyên cần.

---
## Tính năng chính

### Phân quyền người dùng
- **Admin**
  - Quản lý hệ thống
  - Xem & xuất thống kê chuyên cần
- **Lecturer (Giảng viên)**
  - Ghi khuôn mặt sinh viên
  - Điểm danh lớp học
  - Xem danh sách điểm danh
  - Thống kê % chuyên cần
  - Xuất dữ liệu CSV / Excel
- **Student (Sinh viên)**
  - Check-in điểm danh bằng khuôn mặt

---

### Nhận diện khuôn mặt
- Sử dụng **InsightFace**
- Trích xuất embedding khuôn mặt
- So khớp để điểm danh tự động

---

### Xuất dữ liệu
- Xuất **CSV** danh sách điểm danh
- Xuất **Excel** tổng hợp chuyên cần
- Hỗ trợ lọc theo:
  - Mã lớp
  - Khoảng thời gian

---

## Kiến trúc hệ thống

    attendance-system/
    ├── app/ # Backend (FastAPI)
    │ ├── routes/ # API routes
    │ ├── services/ # Business logic
    │ ├── models/ # Data models
    │ ├── utils/ # Auth, JWT, helpers
    │ └── main.py # Entry point
    │
    ├── frontend/ # Frontend (Streamlit)
    │ ├── pages/ # Admin / Lecturer / Student UI
    │ └── app.py
    │
    ├── requirements.txt
    ├── README.md
    └── .gitignore

## Công nghệ sử dụng

    |  Thành phần  |  Công nghệ  |
    |--------------|-------------|
    | Backend      | FastAPI     |
    | Frontend     | Streamlit   |
    | Database     | MongoDB     |
    | Face 
     Recognition   | InsightFace |
    | Auth         | JWT         |
    | Visualization| Pandas,
    |              |  Matplotlib |

---

## Cài đặt & chạy hệ thống
### 1️. Clone repository
    git clone https://github.com/RiinaRina/attendance-system.git
    cd attendance-system

### 2. TẠO MÔI TRƯỜNG ẢO (RẤT QUAN TRỌNG)
    py -3.9 -m venv venv (phải là python ver-3.9)

Kích hoạt:

    venv\Scripts\activate

-> Terminal sẽ có (venv)

### 3. CÀI THƯ VIỆN (THEO THỨ TỰ)
Bước 1: nâng pip
    python -m pip install --upgrade pip

Bước 2: cài TV trước
    pip install numpy
    pip install onnxruntime
    pip install streamlit requests
    pip install python-multipart

Bước 3: cài InsightFace
    pip install insightface 

Bước 4: cài các thư viện còn lại
    pip install -r requirements.txt

Bước 5: Chạy Backend
    uvicorn app.main:app

API: http://localhost:8000/docs

Bước 6: Chạy Frontend
    cd frontend
    streamlit run app.py

Tài khoản mẫu
Role	    Username	    Password
Admin	    Admin	        admin1234
Lecturer	NgoQuynhThu	    quynhthu

## API chính

    POST /auth/login

    POST /lecturer/register-face/{student_id}

    POST /student/check-in

    GET /export/attendance

    GET /export/summary/{class_code}

    GET /export/summary/excel/{class_code}

## Tác giả

Sinh viên: Phạm Thị Thùy Ngân

MSSV: 20225369

Môn học: Project 3

GVHD: Ngô Quỳnh Thu
