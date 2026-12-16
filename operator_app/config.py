from __future__ import annotations
import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    lmstudio_base_url: str = os.getenv("LO_LMSTUDIO_URL", "http://127.0.0.1:1234/v1")
    lmstudio_model: str = os.getenv("LO_LMSTUDIO_MODEL", "local-model")
    request_timeout: float = float(os.getenv("LO_REQUEST_TIMEOUT", "90"))
    database_path: str = os.getenv("LO_DATABASE", "data/local_operator.sqlite3")

    @classmethod
    def load(cls) -> "Settings":
        return cls()
