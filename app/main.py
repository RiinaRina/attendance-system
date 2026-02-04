from fastapi import FastAPI
from app.routes import auth, admin, lecturer, student, export

app = FastAPI(title="AI Face Attendance System")

app.include_router(auth.router, prefix="/auth")
app.include_router(admin.router, prefix="/admin")
app.include_router(lecturer.router, prefix="/lecturer")
app.include_router(student.router, prefix="/student")
app.include_router(export.router, prefix="/export", tags=["Export"])

@app.on_event("startup")
def startup():
    print("App startup OK")