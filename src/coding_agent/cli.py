from __future__ import annotations

from pathlib import Path
import typer

from .config.loader import load_config
from .core.orchestrator import run_task
from .core.session import AgentTask
from .core.reporter import print_result
from .runtime.detect import detect_project
from .runtime.presets import default_commands
from .vcs.git import is_repo, repo_root

app = typer.Typer(add_completion=False, no_args_is_help=True)


def _require_repo() -> Path:
    cwd = Path.cwd()
    if not is_repo(cwd):
        raise typer.Exit(code=1)
    return repo_root(cwd)


@app.command()
def doctor() -> None:
    from .runtime.runner import check_environment

    try:
        repo = _require_repo()
    except typer.Exit:
        typer.echo("Not a git repository. Initialize git and retry.")
        raise

    result = check_environment(repo)
    typer.echo(result)


@app.command()
def init() -> None:
    _ = _require_repo()
    typer.echo("init: Not implemented yet (Phase 4)")


@app.command()
def update() -> None:
    _ = _require_repo()
    typer.echo("update: Not implemented yet (Phase 7)")


@app.command()
def ask(prompt: str) -> None:
    _ = _require_repo()
    typer.echo("ask: Not implemented yet (Phase 5)")
    typer.echo(f"prompt: {prompt}")


@app.command()
def add(feature: str) -> None:
    _ = _require_repo()
    typer.echo("add: Not implemented yet (Phase 5)")
    typer.echo(f"feature: {feature}")


@app.command()
def refactor(target: str) -> None:
    _ = _require_repo()
    typer.echo("refactor: Not implemented yet (Phase 5)")
    typer.echo(f"target: {target}")


@app.command()
def fix(run: str = typer.Option(..., "--run"), goal: str | None = None) -> None:
    repo = _require_repo()
    config = load_config(repo)
    _ = detect_project(repo)
    _ = default_commands(_)

    task = AgentTask(kind="fix", prompt="", run_cmd=run, goal=goal)
    result = run_task(task, repo, config)
    print_result(result)
    raise typer.Exit(code=0 if result.success else 1)


if __name__ == "__main__":
    app()
