from __future__ import annotations

from pathlib import Path


def build_repomap(repo_root: Path, roots: list[str], ignore: list[str]) -> dict:
    return {"repo_root": str(repo_root), "roots": roots, "ignore": ignore}


def save_repomap(repo_cache_dir: Path, repomap: dict) -> None:
    repo_cache_dir.mkdir(parents=True, exist_ok=True)
    (repo_cache_dir / "repomap.json").write_text(str(repomap), encoding="utf-8")
