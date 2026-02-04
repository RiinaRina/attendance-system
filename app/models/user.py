def user_model(user):
    return {
        "id": str(user["_id"]),
        "username": user["username"],
        "role": user["role"]
    }
