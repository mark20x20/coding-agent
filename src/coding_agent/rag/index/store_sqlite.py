from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sqlite3

from ...core.session import Chunk


def upsert_chunks(_: list[Chunk]) -> None:
    return None


def get_chunk(_: str) -> Chunk | None:
    return None


def list_chunks(paths: list[str] | None = None) -> list[Chunk]:
    return []
