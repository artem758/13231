from core import ModuleController, SessionManager
from ui.screens.main_screen import MainScreen
from config.routes import load_routes

if __name__ == "__main__":
    session = SessionManager()
    controller = ModuleController()

    routes = load_routes()
    ui = MainScreen(routes, controller, session)
    ui.run()