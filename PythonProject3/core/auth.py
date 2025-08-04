# auth.py
from kivy.uix.screenmanager import Screen
from core import state

class AuthScreen(Screen):
    def login(self):
        email = self.ids.email.text
        password = self.ids.password.text

        if email == 'admin@example.com' and password == '12345':
            state.is_authorized = True
            self.manager.current = 'profile'
        else:
            self.ids.status.text = 'Неверный логин или пароль'
