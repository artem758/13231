from PyQt5.QtWidgets import QPushButton, QApplication
from PyQt5.QtGui import QPalette, QColor

class ThemeSwitcher(QPushButton):
    def __init__(self, parent=None):
        super().__init__("Сменить тему", parent)
        self.dark_mode = False
        self.clicked.connect(self.toggle_theme)

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        app = QApplication.instance()
        if not app:
            print("⚠️ QApplication не запущен")
            return

        palette = QPalette()

        if self.dark_mode:
            palette.setColor(QPalette.Window, QColor(53, 53, 53))
            palette.setColor(QPalette.WindowText, QColor(255, 255, 255))
            palette.setColor(QPalette.Base, QColor(25, 25, 25))
            palette.setColor(QPalette.Text, QColor(255, 255, 255))
            palette.setColor(QPalette.Button, QColor(53, 53, 53))
            palette.setColor(QPalette.ButtonText, QColor(255, 255, 255))
            print("🌙 Тёмная тема активирована")
        else:
            palette = app.style().standardPalette()
            print("☀️ Светлая тема активирована")

        app.setPalette(palette)

