from __future__ import annotations
import httpx
from .config import Settings

class LMStudioClient:
    def __init__(self, settings: Settings):
        self.settings = settings

    async def chat(self, messages: list[dict[str, str]]) -> str:
        url = self.settings.lmstudio_base_url.rstrip("/") + "/chat/completions"
        payload = {"model": self.settings.lmstudio_model, "messages": messages, "temperature": 0.2}
        async with httpx.AsyncClient(timeout=self.settings.request_timeout) as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()
            data = response.json()
        return data["choices"][0]["message"]["content"]

    async def health(self) -> dict:
        url = self.settings.lmstudio_base_url.rstrip("/") + "/models"
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.get(url)
            response.raise_for_status()
            return response.json()
