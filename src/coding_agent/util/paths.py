from __future__ import annotations

from pathlib import Path


def cache_root() -> Path:
    return Path.home() / ".coding-agent" / "cache"


def repo_cache_dir(repo_hash: str) -> Path:
    return cache_root() / repo_hash


def runs_dir(repo_hash: str) -> Path:
    return repo_cache_dir(repo_hash) / "runs"
