import sys
from PySide6.QtWidgets import QApplication, QMainWindow  # или PyQt6 / PyQt5
from ui_main import Ui_MainWindow


class Calendarr(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow
        self.ui.setupUi(self)

        self.load_styles("style.qss")
        self.ui.date.setText("Декабрь 2026")
        for row_idx in range(self.ui.verticalLayout.count()):
            row = self.ui.verticalLayout.itemAt(row_idx).layout()
            self.day_buttons.extend(row.itemAt(j).widget() for j in range(row.count()))
        print(self.day_buttons)
        
        
app = QApplication(sys.argv)

# Подключаем вынесенные стили
# with open("style.qss", "r", encoding="utf-8") as f:
#     app.setStyleSheet(f.read())

# window = QMainWindow()
# ui = Ui_MainWindow()
# ui.setupUi(window)
# window.show()

# sys.exit(app.exec())