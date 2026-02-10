from __future__ import annotations

from typing import Any

from .local_ollama import chat as local_chat, embed as local_embed


def chat(messages: list[dict[str, Any]], model: str, temperature: float) -> str:
    return local_chat(messages, model, temperature)


def embed(texts: list[str], model: str) -> list[list[float]]:
    return local_embed(texts, model)
