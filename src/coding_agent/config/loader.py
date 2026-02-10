from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any
import yaml

from .schema import AgentConfig, CommandsConfig, EmbeddingsConfig, LlmConfig, LimitsConfig, ProjectConfig, RagConfig
from ..runtime.detect import ProjectType, detect_project
from ..runtime.presets import default_commands


SAFE_DEFAULT_ALLOWLIST = [
    "pytest",
    "ruff",
    "mypy",
    "python",
    "python3",
    "flutter",
    "dart",
]


def _deep_update(base: dict[str, Any], updates: dict[str, Any]) -> dict[str, Any]:
    for key, value in updates.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            base[key] = _deep_update(base[key], value)
        else:
            base[key] = value
    return base


def _config_from_dict(data: dict[str, Any]) -> AgentConfig:
    return AgentConfig(
        project=ProjectConfig(**data.get("project", {})),
        commands=CommandsConfig(**data.get("commands", {})),
        limits=LimitsConfig(**data.get("limits", {})),
        rag=RagConfig(**data.get("rag", {})),
        llm=LlmConfig(**data.get("llm", {})),
        embeddings=EmbeddingsConfig(**data.get("embeddings", {})),
    )


def _default_config(project_type: ProjectType) -> AgentConfig:
    cmds = default_commands(project_type)
    config = AgentConfig()
    config.commands = CommandsConfig(**cmds)
    config.limits.allowlist = list(SAFE_DEFAULT_ALLOWLIST)
    return config


def load_config(repo_root: Path) -> AgentConfig:
    project_type = detect_project(repo_root)
    config = _default_config(project_type)
    path = repo_root / ".agent.yaml"
    if not path.exists():
        return config
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    merged = _deep_update(asdict(config), raw)
    return _config_from_dict(merged)
