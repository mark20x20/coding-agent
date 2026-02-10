from __future__ import annotations

import shlex

OUTPUT_CAP_BYTES = 2 * 1024 * 1024
DEFAULT_MAX_PATCH_LINES = 500
DEFAULT_MAX_ATTEMPTS = 6
DEFAULT_CMD_TIMEOUT_SEC = 600

FORBIDDEN_TOKENS = [";", "&&", "||", "|", ">", "<"]
SAFE_PYTHON_MODULES = {"pytest", "ruff", "mypy"}


def is_allowed_command(cmd: str, allowlist: list[str]) -> bool:
    if not cmd.strip():
        return False
    for token in FORBIDDEN_TOKENS:
        if token in cmd:
            return False
    try:
        parts = shlex.split(cmd)
    except ValueError:
        return False
    if not parts:
        return False
    first = parts[0]
    if first in allowlist:
        return True
    if len(parts) >= 3 and parts[0] in {"python", "python3"} and parts[1] == "-m":
        return parts[2] in SAFE_PYTHON_MODULES
    return False
