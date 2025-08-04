# chat.py

from datetime import datetime

class Chat:
    def __init__(self, title, messages=None):
        self.title = title
        self.created_at = datetime.now()
        self.messages = messages or []

    def add_message(self, role, content):
        self.messages.append({"role": role, "content": content, "timestamp": datetime.now()})

    def export(self):
        # вернёт структуру для сохранения
        return {
            "title": self.title,
            "created_at": self.created_at.isoformat(),
            "messages": self.messages
        }wsl --install

