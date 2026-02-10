from __future__ import annotations

from pathlib import Path

from .session import AgentResult, AgentTask
from .session import Session
from .policies import DEFAULT_MAX_ATTEMPTS, DEFAULT_MAX_PATCH_LINES
from ..config.schema import AgentConfig
from ..llm.local_ollama import chat
from ..runtime.runner import run
from ..runtime.sandbox_worktree import cleanup_worktree, create_worktree
from ..util.text import diff_stats, extract_first_diff
from ..vcs.git import apply_patch, changed_files


def run_task(task: AgentTask, repo_root: Path, config: AgentConfig) -> AgentResult:
    if task.kind == "fix" and task.run_cmd:
        return loop_fix(task.run_cmd, task.goal, repo_root, config)
    summary = f"{task.kind}: Not implemented yet"
    return AgentResult(success=False, summary=summary, changed_files=[], attempts=0)


def loop_fix(run_cmd: str, goal: str | None, repo_root: Path, config: AgentConfig) -> AgentResult:
    session = Session.start(repo_root)
    handle = None
    attempts = 0
    success = False
    stop_reason = ""
    try:
        handle = create_worktree(repo_root)
        allowlist = config.limits.allowlist
        max_attempts = config.limits.max_attempts or DEFAULT_MAX_ATTEMPTS
        max_patch_lines = config.limits.max_patch_lines or DEFAULT_MAX_PATCH_LINES
        timeout = config.limits.cmd_timeout_sec

        while attempts < max_attempts:
            attempts += 1
            result = run(run_cmd, handle.path, timeout, allowlist)
            session.save_run(result)
            if result.exit_code == 0:
                success = True
                break

            prompt = _build_patch_prompt(run_cmd, goal, result.stdout, result.stderr)
            llm_text = chat(
                messages=[
                    {"role": "system", "content": _system_prompt()},
                    {"role": "user", "content": prompt},
                ],
                model=config.llm.model,
                temperature=config.llm.temperature,
            )
            diff_text = extract_first_diff(llm_text)
            if not diff_text:
                stop_reason = "No diff produced by LLM"
                break
            if _count_lines(diff_text) > max_patch_lines:
                stop_reason = "Patch too large"
                break
            session.save_patch(diff_text)
            apply_result = apply_patch(handle.path, diff_text)
            if not apply_result.ok:
                stop_reason = f"Patch apply failed: {apply_result.message}"
                break

        if not success and not stop_reason:
            stop_reason = "Max attempts reached"

        changed = changed_files(handle.path) if handle else []
        diff_summary = ""
        if changed:
            diff_summary = diff_stats(_safe_diff(handle.path))

        summary_lines = [
            f"Command: {run_cmd}",
            f"Attempts: {attempts}",
            f"Status: {'PASS' if success else 'FAIL'}",
            f"Changed files: {', '.join(changed) if changed else 'None'}",
            f"Diff summary: {diff_summary or 'None'}",
        ]
        if not success:
            summary_lines.append(f"Stop reason: {stop_reason}")
            summary_lines.append("Recommended next actions: review logs and refine the goal or command.")
        summary = "\n".join(summary_lines)
        session.save_summary(summary)
        return AgentResult(success=success, summary=summary, changed_files=changed, attempts=attempts)
    finally:
        if handle:
            cleanup_worktree(handle)


def _build_patch_prompt(run_cmd: str, goal: str | None, stdout: str, stderr: str) -> str:
    goal_line = f"Goal: {goal}\n" if goal else ""
    return (
        "You are a coding agent. Produce a unified diff only. No extra text.\n"
        f"Command: {run_cmd}\n"
        f"{goal_line}"
        "STDOUT:\n"
        f"{stdout}\n"
        "STDERR:\n"
        f"{stderr}\n"
        "Return ONLY a unified diff that fixes the issue."
    )


def _system_prompt() -> str:
    return (
        "You are a precise code-fixing assistant. Return only a unified diff. "
        "Do not include Markdown fences or explanations."
    )


def _count_lines(diff_text: str) -> int:
    return len(diff_text.splitlines())


def _safe_diff(path: Path) -> str:
    from subprocess import run as sprun, PIPE

    proc = sprun(["git", "diff"], cwd=path, text=True, stdout=PIPE, stderr=PIPE)
    return proc.stdout
