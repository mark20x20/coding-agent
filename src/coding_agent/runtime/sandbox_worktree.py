from __future__ import annotations

from pathlib import Path
import time
import uuid
import subprocess

from ..core.session import SandboxHandle
from ..util.hashing import repo_hash
from ..util.paths import runs_dir


def create_worktree(repo_root: Path, base_ref: str = "HEAD") -> SandboxHandle:
    worktree_name = time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:6]
    worktree_root = runs_dir(repo_hash(repo_root)) / "worktrees" / worktree_name
    worktree_root.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["git", "worktree", "add", "--detach", str(worktree_root), base_ref],
        cwd=repo_root,
        check=True,
    )
    return SandboxHandle(path=worktree_root, worktree_name=worktree_name)


def cleanup_worktree(handle: SandboxHandle) -> None:
    subprocess.run(["git", "worktree", "remove", "--force", str(handle.path)], check=False)
