class SessionManager:
    def __init__(self):
        self.active_sessions = {}

    def start(self, user_id):
        self.active_sessions[user_id] = {"history": [], "status": "active"}

    def append(self, user_id, msg):
        if user_id in self.active_sessions:
            self.active_sessions[user_id]["history"].append(msg)

    def get(self, user_id):
        return self.active_sessions.get(user_id, {})