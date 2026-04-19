import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("API_KEY")

# Initialize client
client = OpenAI(api_key=API_KEY)


def call_llm(prompt):
    """
    Main LLM interface (OpenAI + fallback)
    """

    if not API_KEY:
        return mock_llm_response(prompt)

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are an ERP assistant that converts user queries into action steps."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        print("LLM Error:", e)
        return mock_llm_response(prompt)


# -------------------------------
# FALLBACK (if API fails)
# -------------------------------
def mock_llm_response(prompt):
    prompt = prompt.lower()

    if "attendance" in prompt:
        return "get_attendance, analyze_attendance"

    if "marks" in prompt:
        return "get_marks, analyze_marks"

    if "leave" in prompt:
        return "apply_leave"

    return "get_attendance"