from tools.attendance import get_attendance, analyze_attendance
from tools.marks import get_marks, analyze_marks
from tools.leave import apply_leave
from tools.feedback import submit_feedback


def execute_plan(plan, user_id):
    """
    Executes planned steps and returns final response
    """

    steps = plan.get("steps", [])
    intent = plan.get("intent", "unknown")

    data = None
    response = ""

    for step in steps:

        if step == "get_attendance":
            data = get_attendance(user_id)

        elif step == "analyze_attendance":
            response = analyze_attendance(data)

        elif step == "get_marks":
            data = get_marks(user_id)

        elif step == "analyze_marks":
            response = analyze_marks(data)

        elif step == "apply_leave":
            response = apply_leave(user_id)

        elif step == "submit_feedback":
            response = submit_feedback(user_id)

    if intent == "unknown":
        return "Sorry, I couldn't understand your request."

    return f"🤖 Here's what I found:\n\n{response}"