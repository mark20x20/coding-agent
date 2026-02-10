from __future__ import annotations

from pathlib import Path
import subprocess

from ..core.session import ApplyResult


def is_repo(path: Path) -> bool:
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "--is-inside-work-tree"],
            cwd=path,
            text=True,
            capture_output=True,
            check=False,
        )
        return proc.returncode == 0 and proc.stdout.strip() == "true"
    except FileNotFoundError:
        return False


def repo_root(path: Path) -> Path:
    proc = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        cwd=path,
        text=True,
        capture_output=True,
        check=True,
    )
    return Path(proc.stdout.strip())


def changed_files(repo_path: Path) -> list[str]:
    proc = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=repo_path,
        text=True,
        capture_output=True,
        check=True,
    )
    files = []
    for line in proc.stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            files.append(parts[1])
    return files


def get_diff(repo_path: Path) -> str:
    proc = subprocess.run(
        ["git", "diff"],
        cwd=repo_path,
        text=True,
        capture_output=True,
        check=True,
    )
    return proc.stdout


def apply_patch(repo_path: Path, diff_text: str) -> ApplyResult:
    proc = subprocess.run(
        ["git", "apply", "--whitespace=nowarn"],
        cwd=repo_path,
        input=diff_text,
        text=True,
        capture_output=True,
    )
    if proc.returncode == 0:
        return ApplyResult(ok=True, message="applied")
    return ApplyResult(ok=False, message=proc.stderr.strip() or "apply failed")
