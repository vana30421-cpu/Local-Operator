from __future__ import annotations
import sys
from PySide6.QtWidgets import QApplication
from .config import Settings
from .store import Store
from .ui import MainWindow

def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Local Operator")
    settings = Settings.load()
    store = Store(settings.database_path)
    window = MainWindow(settings, store)
    window.show()
    return app.exec()
