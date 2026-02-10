from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ProjectConfig:
    roots: list[str] = field(default_factory=lambda: ["."])
    ignore: list[str] = field(default_factory=list)


@dataclass
class CommandsConfig:
    setup: list[str] = field(default_factory=list)
    test: str = ""
    lint: str = ""
    format: str = ""
    typecheck: str = ""


@dataclass
class LimitsConfig:
    max_patch_lines: int = 500
    max_attempts: int = 6
    cmd_timeout_sec: int = 600
    allowlist: list[str] = field(default_factory=list)


@dataclass
class RagConfig:
    enable: bool = True
    bm25_topk: int = 20
    vector_topk: int = 20
    rerank_topk: int = 10
    include_repomap: bool = True
    max_context_chars: int = 45000


@dataclass
class LlmConfig:
    mode: str = "local"
    model: str = "qwen2.5-coder:7b"
    temperature: float = 0.1


@dataclass
class EmbeddingsConfig:
    provider: str = "ollama"
    model: str = "nomic-embed-text"


@dataclass
class AgentConfig:
    project: ProjectConfig = field(default_factory=ProjectConfig)
    commands: CommandsConfig = field(default_factory=CommandsConfig)
    limits: LimitsConfig = field(default_factory=LimitsConfig)
    rag: RagConfig = field(default_factory=RagConfig)
    llm: LlmConfig = field(default_factory=LlmConfig)
    embeddings: EmbeddingsConfig = field(default_factory=EmbeddingsConfig)
