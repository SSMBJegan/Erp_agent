# tools/marks.py

from services.erp_api import fetch_marks_api
from utils.constants import PASS_MARK


def get_marks(user_id):
    """
    Fetch marks from service layer
    """
    return fetch_marks_api(user_id)


def analyze_marks(data):
    """
    Analyze marks and generate insights
    """
    if not data:
        return "No marks data available."

    total = sum(data.values())
    avg = total / len(data)

    weak_subjects = [sub for sub, mark in data.items() if mark < PASS_MARK]

    result = f"📊 Your average score is {round(avg, 2)}.\n"

    if weak_subjects:
        result += "⚠️ You need improvement in: " + ", ".join(weak_subjects)
    else:
        result += "✅ You are performing well in all subjects."

    return result