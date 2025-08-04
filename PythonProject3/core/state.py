class AppState:
    def __init__(self):
        self.user = None
        self.last_input = ""
        self.voice_active = False
        self.current_screen = "start"

state = AppState()
