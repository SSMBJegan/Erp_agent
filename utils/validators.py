# utils/validators.py

def validate_input(text):
    """
    Validate user input
    """
    if not text:
        return False, "Input cannot be empty"

    if len(text.strip()) == 0:
        return False, "Input cannot be blank"

    return True, ""


def validate_user(user_id):
    """
    Validate user ID
    """
    if not user_id:
        return False

    return True