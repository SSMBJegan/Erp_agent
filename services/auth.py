# services/auth.py

# Mock users database
USERS = {
    "student_1": {
        "password": "123",
        "name": "Jegan",
        "role": "student"
    }
}


def login(user_id, password):
    """
    Validate user login
    """
    user = USERS.get(user_id)

    if not user:
        return {"status": False, "message": "User not found"}

    if user["password"] != password:
        return {"status": False, "message": "Invalid password"}

    return {
        "status": True,
        "message": "Login successful",
        "user": user
    }