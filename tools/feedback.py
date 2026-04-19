# tools/feedback.py

from services.erp_api import submit_feedback_api


def submit_feedback(user_id):
    """
    Submit feedback via service layer
    """
    success = submit_feedback_api(user_id)

    if success:
        return "✅ Feedback submitted successfully."
    
    return "❌ Failed to submit feedback."