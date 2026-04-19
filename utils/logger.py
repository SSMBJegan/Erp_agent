# utils/logger.py

from datetime import datetime


def log(message, level="INFO"):
    """
    Simple logger function
    """
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{level}] {time} - {message}")


def log_error(message):
    log(message, level="ERROR")


def log_warning(message):
    log(message, level="WARNING")