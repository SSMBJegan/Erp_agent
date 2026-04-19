# tools/leave.py

from services.erp_api import apply_leave_api


def apply_leave(user_id):
    """
    Apply leave via service layer
    """
    success = apply_leave_api(user_id)

    if success:
        return "📝 Leave applied successfully."
    
    return "❌ Failed to apply leave."