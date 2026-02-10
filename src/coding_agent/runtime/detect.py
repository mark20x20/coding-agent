from __future__ import annotations

from enum import Enum
from pathlib import Path


class ProjectType(str, Enum):
    PYTHON = "python"
    FLUTTER = "flutter"
    UNKNOWN = "unknown"


def detect_project(repo_root: Path) -> ProjectType:
    if (repo_root / "pyproject.toml").exists() or (repo_root / "requirements.txt").exists():
        return ProjectType.PYTHON
    if (repo_root / "pubspec.yaml").exists():
        return ProjectType.FLUTTER
    return ProjectType.UNKNOWN
