from __future__ import annotations

from .detect import ProjectType


def default_commands(project_type: ProjectType) -> dict:
    if project_type == ProjectType.PYTHON:
        return {
            "setup": [],
            "test": "pytest -q",
            "lint": "ruff check .",
            "format": "",
            "typecheck": "mypy .",
        }
    if project_type == ProjectType.FLUTTER:
        return {
            "setup": [],
            "test": "flutter test",
            "lint": "flutter analyze",
            "format": "",
            "typecheck": "",
        }
    return {
        "setup": [],
        "test": "",
        "lint": "",
        "format": "",
        "typecheck": "",
    }
