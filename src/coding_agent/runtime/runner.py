from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import time

from ..core.policies import OUTPUT_CAP_BYTES, is_allowed_command
from ..core.session import RunResult
from ..util.text import truncate_text


def run(cmd: str, cwd: Path, timeout: int, allowlist: list[str]) -> RunResult:
    if not is_allowed_command(cmd, allowlist):
        return RunResult(cmd=cmd, exit_code=126, stdout="", stderr="Command blocked", duration_sec=0.0, truncated=False)

    start = time.perf_counter()
    proc = subprocess.Popen(
        cmd,
        cwd=cwd,
        text=True,
        shell=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        stdout, stderr = proc.communicate()
        duration = time.perf_counter() - start
        stdout, stdout_trunc = truncate_text(stdout, OUTPUT_CAP_BYTES)
        stderr, stderr_trunc = truncate_text(stderr, OUTPUT_CAP_BYTES)
        return RunResult(
            cmd=cmd,
            exit_code=124,
            stdout=stdout,
            stderr=stderr + "\n[timeout]",
            duration_sec=duration,
            truncated=stdout_trunc or stderr_trunc,
        )

    duration = time.perf_counter() - start
    stdout, stdout_trunc = truncate_text(stdout, OUTPUT_CAP_BYTES)
    stderr, stderr_trunc = truncate_text(stderr, OUTPUT_CAP_BYTES)
    return RunResult(
        cmd=cmd,
        exit_code=proc.returncode or 0,
        stdout=stdout,
        stderr=stderr,
        duration_sec=duration,
        truncated=stdout_trunc or stderr_trunc,
    )


def check_environment(repo_root: Path) -> str:
    checks = []
    checks.append(_check_tool("git", ["git", "--version"]))
    checks.append(_check_tool("rg", ["rg", "--version"]))
    checks.append(_check_tool("ollama", ["ollama", "--version"]))
    checks.append(("repo_root", str(repo_root), True))

    lines = ["doctor:"]
    for name, detail, ok in checks:
        status = "OK" if ok else "FAIL"
        lines.append(f"- {name}: {status} ({detail})")
    return "\n".join(lines)


def _check_tool(name: str, cmd: list[str]) -> tuple[str, str, bool]:
    if not shutil.which(cmd[0]):
        return name, "not found", False
    proc = subprocess.run(cmd, text=True, capture_output=True)
    if proc.returncode != 0:
        return name, proc.stderr.strip() or "error", False
    return name, proc.stdout.strip().splitlines()[0], True
