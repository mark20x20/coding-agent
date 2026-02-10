from __future__ import annotations

import re

BEARER_RE = re.compile(r"Bearer\s+[A-Za-z0-9\-\._~\+\/]+=*")
AWS_RE = re.compile(r"AKIA[0-9A-Z]{16}")
PRIVATE_KEY_RE = re.compile(r"-----BEGIN PRIVATE KEY-----[\s\S]+?-----END PRIVATE KEY-----")


def mask_text(text: str) -> str:
    text = BEARER_RE.sub("Bearer [REDACTED]", text)
    text = AWS_RE.sub("AKIA[REDACTED]", text)
    text = PRIVATE_KEY_RE.sub("[REDACTED PRIVATE KEY]", text)
    return text
