from __future__ import annotations
import sys
from PySide6.QtWidgets import QApplication
from .config import Settings
from .store import Store
from .ui import MainWindow

def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Local Operator")
    defaults = Settings.load()
    store = Store(defaults.database_path)
    settings = Settings(
        lmstudio_base_url=store.get_setting("lmstudio_base_url", defaults.lmstudio_base_url),
        lmstudio_model=store.get_setting("lmstudio_model", defaults.lmstudio_model),
        request_timeout=defaults.request_timeout,
        database_path=defaults.database_path
    )
    window = MainWindow(settings, store)
    window.show()
    return app.exec()
