# tools/email.py

def send_email(user_id, message="Your request has been processed"):
    """
    Simulate sending email
    """
    if not user_id:
        return "❌ Invalid user."

    return f"📧 Email sent to {user_id}: {message}"