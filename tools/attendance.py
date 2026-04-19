# tools/attendance.py

from services.erp_api import fetch_attendance_api
from utils.constants import ATTENDANCE_THRESHOLD


def get_attendance(user_id):
    """
    Fetch attendance records and calculate percentage
    """
    records = fetch_attendance_api(user_id)

    total = len(records)
    present = sum(1 for r in records if r.get("present"))

    percentage = (present / total) * 100 if total > 0 else 0

    return {
        "percentage": round(percentage, 2),
        "total": total,
        "attended": present
    }


def analyze_attendance(data):
    """
    Analyze attendance and generate response
    """
    if not data:
        return "No attendance data available."

    percentage = data.get("percentage", 0)

    if percentage < ATTENDANCE_THRESHOLD:
        needed = ATTENDANCE_THRESHOLD - percentage
        return (
            f"⚠️ Your attendance is {percentage}%. "
            f"You are below {ATTENDANCE_THRESHOLD}%.\n"
            f"You need to improve by {round(needed, 2)}%."
        )

    return f"✅ Your attendance is {percentage}%. You are safe for exams."