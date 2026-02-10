from __future__ import annotations

from typing import Any
import httpx

OLLAMA_URL = "http://localhost:11434"


def chat(messages: list[dict[str, Any]], model: str, temperature: float) -> str:
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {"temperature": temperature},
    }
    response = httpx.post(f"{OLLAMA_URL}/api/chat", json=payload, timeout=120.0)
    response.raise_for_status()
    data = response.json()
    return data.get("message", {}).get("content", "")


def embed(texts: list[str], model: str) -> list[list[float]]:
    results: list[list[float]] = []
    for text in texts:
        payload = {"model": model, "prompt": text}
        response = httpx.post(f"{OLLAMA_URL}/api/embeddings", json=payload, timeout=120.0)
        response.raise_for_status()
        data = response.json()
        results.append(data.get("embedding", []))
    return results
