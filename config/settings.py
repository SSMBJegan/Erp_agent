# config/settings.py

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# -------------------------------
# APP SETTINGS
# -------------------------------
APP_NAME = "Agentic ERP Assistant"
DEBUG = True

# -------------------------------
# USER SETTINGS
# -------------------------------
DEFAULT_USER_ID = "student_1"

# -------------------------------
# AI SETTINGS
# -------------------------------
USE_LLM = True  # Change to True when using OpenAI
LLM_MODEL = "gpt-4o-mini"

# -------------------------------
# API KEYS (optional now)
# -------------------------------
API_KEY = os.getenv("API_KEY")

# -------------------------------
# DATABASE SETTINGS (future)
# -------------------------------
DB_TYPE = "mock"   # options: mock / sqlite / mongodb