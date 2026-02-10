from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Literal
import time
import uuid

from ..util.hashing import repo_hash
from ..util.paths import runs_dir
from ..util.secrets import mask_text


@dataclass
class RunResult:
    cmd: str
    exit_code: int
    stdout: str
    stderr: str
    duration_sec: float
    truncated: bool


@dataclass
class Chunk:
    id: str
    path: str
    language: str
    symbol: str | None
    start_line: int | None
    end_line: int | None
    text: str
    meta: dict


@dataclass
class Candidate:
    chunk_id: str
    bm25_score: float | None
    vec_score: float | None
    path: str
    preview: str


@dataclass
class PackedContext:
    text: str
    sources: list[dict]


@dataclass
class AgentTask:
    kind: Literal["ask", "fix", "add", "refactor"]
    prompt: str
    run_cmd: str | None
    goal: str | None


@dataclass
class AgentResult:
    success: bool
    summary: str
    changed_files: list[str]
    attempts: int


@dataclass
class ApplyResult:
    ok: bool
    message: str


@dataclass
class SandboxHandle:
    path: Path
    worktree_name: str


class Session:
    def __init__(self, repo_root: Path, run_id: str) -> None:
        self.repo_root = repo_root
        self.run_id = run_id
        self.root = runs_dir(repo_hash(repo_root)) / run_id
        self.root.mkdir(parents=True, exist_ok=True)
        self._counter = 0

    @classmethod
    def start(cls, repo_root: Path) -> "Session":
        run_id = time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:8]
        return cls(repo_root, run_id)

    def save_run(self, result: RunResult) -> None:
        self._counter += 1
        base = f"run_{self._counter:02d}"
        (self.root / f"{base}_command.txt").write_text(result.cmd, encoding="utf-8")
        (self.root / f"{base}_exit_code.txt").write_text(str(result.exit_code), encoding="utf-8")
        (self.root / f"{base}_duration_sec.txt").write_text(str(result.duration_sec), encoding="utf-8")
        (self.root / f"{base}_stdout.txt").write_text(mask_text(result.stdout), encoding="utf-8")
        (self.root / f"{base}_stderr.txt").write_text(mask_text(result.stderr), encoding="utf-8")

    def save_patch(self, diff_text: str) -> None:
        name = f"patch_{self._counter:02d}.diff"
        (self.root / name).write_text(diff_text, encoding="utf-8")

    def save_summary(self, text: str) -> None:
        (self.root / "summary.md").write_text(text, encoding="utf-8")
