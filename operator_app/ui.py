from __future__ import annotations
from html import escape
import httpx
from PySide6.QtCore import QThread, Signal
from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTextEdit, QLineEdit, QPushButton, QLabel, QTabWidget, QFormLayout, QMessageBox)
from .config import Settings
from .store import Store
from .diagnostics import snapshot

class ChatWorker(QThread):
    completed = Signal(str)
    failed = Signal(str)
    def __init__(self, base_url: str, model: str, messages: list[dict]):
        super().__init__()
        self.base_url, self.model, self.messages = base_url, model, messages
    def run(self):
        try:
            response = httpx.post(
                self.base_url.rstrip("/") + "/chat/completions",
                json={"model": self.model, "messages": self.messages, "temperature": 0.2},
                timeout=90
            )
            response.raise_for_status()
            self.completed.emit(response.json()["choices"][0]["message"]["content"])
        except Exception as exc:
            self.failed.emit(f"{type(exc).__name__}: {exc}")

class MainWindow(QMainWindow):
    def __init__(self, settings: Settings, store: Store):
        super().__init__()
        self.settings, self.store = settings, store
        self.setWindowTitle("Local Operator")
        self.resize(1050, 720)
        tabs = QTabWidget()
        tabs.addTab(self._chat_tab(), "Чат")
        tabs.addTab(self._system_tab(), "Система")
        tabs.addTab(self._settings_tab(), "Настройки")
        self.setCentralWidget(tabs)
        self._load_history()

    def _chat_tab(self):
        page = QWidget(); layout = QVBoxLayout(page)
        self.chat = QTextEdit(); self.chat.setReadOnly(True)
        row = QHBoxLayout()
        self.prompt = QLineEdit(); self.prompt.setPlaceholderText("Опишите задачу…")
        self.send = QPushButton("Отправить"); self.send.clicked.connect(self._send)
        self.prompt.returnPressed.connect(self._send)
        row.addWidget(self.prompt, 1); row.addWidget(self.send)
        layout.addWidget(self.chat, 1); layout.addLayout(row)
        return page

    def _load_history(self):
        for item in self.store.history():
            self.chat.append(f"<b>{escape(item['role'])}</b>: {escape(item['content'])}")

    def _send(self):
        prompt = self.prompt.text().strip()
        if not prompt: return
        self.prompt.clear(); self.chat.append(f"<b>Вы</b>: {escape(prompt)}")
        self.store.add_message("user", prompt)
        messages = [{"role":"system","content":
            "Ты локальный помощник Windows. Не утверждай, что выполнил действие без инструмента. "
            "Не предлагай выполнять опасные команды без явного подтверждения пользователя."}]
        messages += self.store.history(limit=24)
        self.send.setEnabled(False)
        self.worker = ChatWorker(self.settings.lmstudio_base_url, self.settings.lmstudio_model, messages)
        self.worker.completed.connect(self._reply)
        self.worker.failed.connect(self._error)
        self.worker.finished.connect(lambda: self.send.setEnabled(True))
        self.worker.start()

    def _reply(self, answer: str):
        self.chat.append(f"<b>Оператор</b>: {escape(answer)}")
        self.store.add_message("assistant", answer)

    def _error(self, error: str):
        self.chat.append(f"<span style='color:#d55'>Ошибка LM Studio: {escape(error)}</span>")

    def _system_tab(self):
        page = QWidget(); layout = QVBoxLayout(page)
        self.system_info = QTextEdit(); self.system_info.setReadOnly(True)
        refresh = QPushButton("Обновить диагностику")
        refresh.clicked.connect(self._refresh_system)
        layout.addWidget(QLabel("Только чтение: CPU, RAM, диск и ОС"))
        layout.addWidget(self.system_info, 1); layout.addWidget(refresh)
        self._refresh_system()
        return page

    def _refresh_system(self):
        self.system_info.setPlainText("\\n".join(f"{k}: {v}" for k,v in snapshot().items()))

    def _settings_tab(self):
        page = QWidget(); form = QFormLayout(page)
        self.url_edit = QLineEdit(self.settings.lmstudio_base_url)
        self.model_edit = QLineEdit(self.settings.lmstudio_model)
        self.model_edit.setPlaceholderText("Точное имя модели из LM Studio")
        save = QPushButton("Сохранить настройки")
        save.clicked.connect(self._save_settings)
        form.addRow("LM Studio URL", self.url_edit)
        form.addRow("Имя модели", self.model_edit)
        form.addRow(save)
        return page

    def _save_settings(self):
        base_url = self.url_edit.text().strip()
        model = self.model_edit.text().strip()
        if not base_url.startswith(("http://127.0.0.1", "http://localhost", "http://[::1]")):
            QMessageBox.warning(self, "Безопасность", "Для локальной модели укажите loopback URL LM Studio.")
            return
        if not model:
            QMessageBox.warning(self, "Настройки", "Укажите точное имя модели из LM Studio.")
            return
        self.store.set_setting("lmstudio_base_url", base_url)
        self.store.set_setting("lmstudio_model", model)
        self.settings = Settings(base_url, model, self.settings.request_timeout, self.settings.database_path)
        self.store.audit("settings.update", "LM Studio endpoint/model changed", "saved")
        QMessageBox.information(self, "Настройки", "Настройки сохранены локально.")
