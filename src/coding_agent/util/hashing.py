from __future__ import annotations

import hashlib
from pathlib import Path


def repo_hash(repo_root: Path) -> str:
    data = str(repo_root).encode("utf-8")
    return hashlib.sha1(data).hexdigest()
