# services/erp_api.py

from services.database import (
    get_attendance_records,
    get_marks_data,
    apply_leave_db,
    store_feedback
)


def fetch_attendance_api(user_id):
    """
    Simulate API call for attendance
    """
    return get_attendance_records(user_id)


def fetch_marks_api(user_id):
    """
    Simulate API call for marks
    """
    return get_marks_data(user_id)


def apply_leave_api(user_id):
    """
    Simulate API call for leave
    """
    return apply_leave_db(user_id)


def submit_feedback_api(user_id):
    """
    Simulate API call for feedback
    """
    return store_feedback(user_id)