# agent/planner.py

from models.llm import call_llm
from config.settings import USE_LLM
from agent.prompts import SYSTEM_PROMPT, PLANNER_PROMPT


def create_plan(user_input):
    """
    Hybrid planner: LLM + fallback
    """

    # 🔥 USE LLM
    if USE_LLM:
        prompt = PLANNER_PROMPT.format(user_input=user_input)

        llm_response = call_llm(prompt)

        steps = []
        response = llm_response.lower()

        if "get_attendance" in response:
            steps.append("get_attendance")

        if "analyze_attendance" in response:
            steps.append("analyze_attendance")

        if "get_marks" in response:
            steps.append("get_marks")

        if "analyze_marks" in response:
            steps.append("analyze_marks")

        if "apply_leave" in response:
            steps.append("apply_leave")

        if "submit_feedback" in response:
            steps.append("submit_feedback")

        if steps:
            return {
                "intent": "llm_generated",
                "steps": steps
            }

    # 🔁 FALLBACK (your old logic)
    text = user_input.lower()

    if "attendance" in text:
        return {
            "intent": "attendance_analysis",
            "steps": ["get_attendance", "analyze_attendance"]
        }

    elif "marks" in text or "performance" in text:
        return {
            "intent": "marks_analysis",
            "steps": ["get_marks", "analyze_marks"]
        }

    elif "leave" in text:
        return {
            "intent": "apply_leave",
            "steps": ["apply_leave"]
        }

    elif "feedback" in text:
        return {
            "intent": "submit_feedback",
            "steps": ["submit_feedback"]
        }

    return {"intent": "unknown", "steps": []}