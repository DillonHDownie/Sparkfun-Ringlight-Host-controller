# serial_manager.py/serial_controller.py
import serial
import serial.tools.list_ports
import threading
import time

class SerialController:
    def __init__(self, baud=115200):
        self.ser = None
        self.baud = baud
        self.thread = None
        self.running = False
        self.callback = None  # GUI can subscribe to messages

    # --- Auto-detect Arduino ---
    def find_arduino(self):
        ports = serial.tools.list_ports.comports()
        for p in ports:
            if ("Arduino" in p.description or 
                "SparkFun" in p.description or
                "USB Serial" in p.description):
                return p.device
        return None

    def connect(self, port=None):
        if port is None:
            port = self.find_arduino()
        if port is None:
            raise RuntimeError("No Arduino found")

        self.ser = serial.Serial(port, self.baud, timeout=0.1)
        time.sleep(2)  # allow Arduino reset
        self.start_reader()

    # --- Background read thread ---
    def start_reader(self):
        self.running = True
        self.thread = threading.Thread(target=self._read_loop, daemon=True)
        self.thread.start()

    def _read_loop(self):
        while self.running:
            if self.ser and self.ser.in_waiting:
                msg = self.ser.readline().decode(errors="ignore").strip()
                if self.callback:
                    self.callback(msg)
            time.sleep(0.01)

    # --- Command sending ---
    def send(self, text: str):
        if not self.ser:
            return
        self.ser.write((text + "\n").encode())

    # Higher-level commands
    def set_grbw(self, g, r, b, w):
        self.send(f"SET_GRBW {g} {r} {b} {w}")

    def set_white(self, w):
        self.send(f"SET_WHITE {w}")

    def ping(self):
        self.send("PING")

    def close(self):
        self.running = False
        if self.ser:
            self.ser.close()