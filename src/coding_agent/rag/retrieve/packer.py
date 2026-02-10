from __future__ import annotations

from ...core.session import PackedContext


def pack(_: str, __: dict, ___: list[object], ____: int) -> PackedContext:
    return PackedContext(text="", sources=[])
