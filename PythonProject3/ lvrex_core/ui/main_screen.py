class MainScreen:
    def __init__(self, routes, controller, session):
        self.routes = routes
        self.controller = controller
        self.session = session

    def run(self):
        print("Добро пожаловать в Elvirex!")
        print("Маршруты:", self.routes)