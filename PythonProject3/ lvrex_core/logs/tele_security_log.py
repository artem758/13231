from datetime import datetime
import os

LOG_FILE = "logs/tele_security.log"

def write_log(user_id: str, action: str, status: str):
    """Логирует действие пользователя"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    message = f"[{timestamp}] User: {user_id} | Action: {action} | Status: {status}"
    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(message + "\n")
