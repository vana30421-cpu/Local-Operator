from __future__ import annotations
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

class Store:
    def __init__(self, path: str):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._init()

    def connect(self):
        db = sqlite3.connect(self.path)
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("PRAGMA foreign_keys=ON")
        return db

    def _init(self):
        with self.connect() as db:
            db.executescript("""
            CREATE TABLE IF NOT EXISTS messages (
              id INTEGER PRIMARY KEY, role TEXT NOT NULL, content TEXT NOT NULL,
              created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS projects (
              id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, instructions TEXT NOT NULL DEFAULT '',
              created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS audit (
              id INTEGER PRIMARY KEY, action TEXT NOT NULL, details TEXT NOT NULL,
              outcome TEXT NOT NULL, created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS settings (
              key TEXT PRIMARY KEY, value TEXT NOT NULL
            );
            """)

    def add_message(self, role: str, content: str):
        with self.connect() as db:
            db.execute("INSERT INTO messages(role,content,created_at) VALUES(?,?,?)",
                       (role, content, datetime.now(timezone.utc).isoformat()))

    def history(self, limit: int = 30) -> list[dict[str, str]]:
        with self.connect() as db:
            rows = db.execute("SELECT role,content FROM messages ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [{"role": r, "content": c} for r, c in reversed(rows)]

    def get_setting(self, key: str, default: str = "") -> str:
        with self.connect() as db:
            row = db.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        return row[0] if row else default

    def set_setting(self, key: str, value: str):
        with self.connect() as db:
            db.execute("INSERT INTO settings(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                       (key, value))

    def audit(self, action: str, details: str, outcome: str):
        with self.connect() as db:
            db.execute("INSERT INTO audit(action,details,outcome,created_at) VALUES(?,?,?,?)",
                       (action, details, outcome, datetime.now(timezone.utc).isoformat()))
