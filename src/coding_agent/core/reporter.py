from __future__ import annotations

from .session import AgentResult


def print_result(result: AgentResult) -> None:
    print(result.summary)
