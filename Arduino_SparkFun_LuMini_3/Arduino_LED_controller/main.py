from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
import sys

app = QApplication(sys.argv)
win = MainWindow()
win.resize(400, 500)
win.show()
sys.exit(app.exec())