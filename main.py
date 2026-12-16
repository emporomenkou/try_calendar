import sys
from PySide6.QtWidgets import QApplication, QMainWindow  # или PyQt6 / PyQt5
from ui_main import Ui_MainWindow


class Calendarr:
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow
        self.ui.setupUi(self)

        self.load_styles("style.qss")

        
app = QApplication(sys.argv)

# Подключаем вынесенные стили
with open("style.qss", "r", encoding="utf-8") as f:
    app.setStyleSheet(f.read())

window = QMainWindow()
ui = Ui_MainWindow()
ui.setupUi(window)
window.show()

sys.exit(app.exec())