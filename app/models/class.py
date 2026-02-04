def class_model(cls):
    return {
        "id": str(cls["_id"]),
        "subject_code": cls["subject_code"],
        "class_code": cls["class_code"],
        "room": cls["room"],
        "time": cls["time"],
        "lecturer_id": cls["lecturer_id"],
        "students": cls.get("students", [])
    }
