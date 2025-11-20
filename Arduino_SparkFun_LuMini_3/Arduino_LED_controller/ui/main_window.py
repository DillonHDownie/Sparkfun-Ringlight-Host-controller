# Arduino_LED_controller/ui/main_window.py
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QSlider,
    QPushButton, QHBoxLayout, QTextEdit
)
from PySide6.QtCore import Qt
from controller.serial_manager import SerialController

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("LuMini GRBW Controller")

        # Serial
        self.serial = SerialController()
        self.serial.callback = self.on_serial_message
        self.serial.connect()

        # Layout
        layout = QVBoxLayout()

        # Sliders
        self.sliders = {}
        for name in ["G", "R", "B", "W"]:
            layout.addWidget(QLabel(name))
            slider = QSlider(Qt.Horizontal)
            slider.setRange(0, 255)
            slider.setValue(0)
            self.sliders[name] = slider
            layout.addWidget(slider)

        # Send button
        send_btn = QPushButton("Send GRBW")
        send_btn.clicked.connect(self.send_grbw)
        layout.addWidget(send_btn)

        # White-only slider
        layout.addWidget(QLabel("White Only"))
        self.white_slider = QSlider(Qt.Horizontal)
        self.white_slider.setRange(0, 255)
        self.white_slider.setValue(0)
        layout.addWidget(self.white_slider)

        white_btn = QPushButton("Send White")
        white_btn.clicked.connect(self.send_white)
        layout.addWidget(white_btn)

        # Ping
        ping_btn = QPushButton("Ping Arduino")
        ping_btn.clicked.connect(self.serial.ping)
        layout.addWidget(ping_btn)

        # Serial output
        self.log = QTextEdit()
        self.log.setReadOnly(True)
        layout.addWidget(self.log)

        self.setLayout(layout)

    def send_grbw(self):
        g = self.sliders["G"].value()
        r = self.sliders["R"].value()
        b = self.sliders["B"].value()
        w = self.sliders["W"].value()
        self.serial.set_grbw(g, r, b, w)

    def send_white(self):
        w = self.white_slider.value()
        self.serial.set_white(w)

    def on_serial_message(self, msg):
        self.log.append(msg)
