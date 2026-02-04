def student_model(st):
    return {
        "id": str(st["_id"]),
        "name": st["name"],
        "student_id": st["student_id"],
        "has_face": st["embedding"] is not None
    }
