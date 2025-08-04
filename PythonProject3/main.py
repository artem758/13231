from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from screens.start_screen import StartScreen
from screens.login_screen import LoginScreen
from screens.register_screen import RegisterScreen
from screens.voice_screen import VoiceScreen
from screens.profile_screen import ProfileScreen

class ElvirexApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(StartScreen(name='start'))
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(RegisterScreen(name='register'))
        sm.add_widget(VoiceScreen(name='voice'))
        sm.add_widget(ProfileScreen(name='profile'))
        return sm

if __name__ == '__main__':
    ElvirexApp().run()

