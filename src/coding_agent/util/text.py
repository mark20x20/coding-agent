from __future__ import annotations

import re


def truncate_text(text: str, cap_bytes: int) -> tuple[str, bool]:
    raw = text.encode("utf-8")
    if len(raw) <= cap_bytes:
        return text, False
    cut = raw[:cap_bytes]
    return cut.decode("utf-8", errors="ignore"), True


def extract_first_diff(text: str) -> str:
    fenced = re.search(r"```(?:diff)?\n(.*?)```", text, flags=re.S)
    if fenced:
        text = fenced.group(1)
    m = re.search(r"^diff --git .+", text, flags=re.M)
    if m:
        return text[m.start():].strip()
    m = re.search(r"^--- .+", text, flags=re.M)
    if m:
        return text[m.start():].strip()
    return ""


def diff_stats(diff_text: str) -> str:
    added = 0
    removed = 0
    for line in diff_text.splitlines():
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("+"):
            added += 1
        elif line.startswith("-"):
            removed += 1
    return f"+{added} -{removed}"
