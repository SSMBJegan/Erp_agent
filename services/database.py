# services/database.py

from datetime import datetime

# 🔥 MOCK DATABASE (can replace with real DB later)

STUDENT_DATA = {
    "student_1": {
        "attendance": [
            {"date": "2026-04-01", "present": True},
            {"date": "2026-04-02", "present": False},
            {"date": "2026-04-03", "present": True},
            {"date": "2026-04-04", "present": True},
            {"date": "2026-04-05", "present": False},
        ],
        "marks": {
            "Math": 45,
            "Physics": 70,
            "English": 60,
            "CS": 80
        },
        "leave_requests": []
    }
}


# -------------------------------
# ATTENDANCE
# -------------------------------
def get_attendance_records(user_id):
    return STUDENT_DATA.get(user_id, {}).get("attendance", [])


# -------------------------------
# MARKS
# -------------------------------
def get_marks_data(user_id):
    return STUDENT_DATA.get(user_id, {}).get("marks", {})


# -------------------------------
# LEAVE
# -------------------------------
def apply_leave_db(user_id):
    today = datetime.now().strftime("%Y-%m-%d")

    STUDENT_DATA[user_id]["leave_requests"].append({
        "date": today,
        "status": "applied"
    })

    return True


# -------------------------------
# FEEDBACK
# -------------------------------
def store_feedback(user_id):
    # just simulate
    return True