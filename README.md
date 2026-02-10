# Coding-Agent

Production-ready local AI coding agent using Ollama + RAG.

Supports:
- Automatic bug fixing
- Code generation
- Refactoring
- Test execution
- Git-safe patching
- Python & Flutter (initial)

---

## 1. Requirements

### System
- Python 3.11+
- Git
- ripgrep (rg)
- Ollama

### Python packages (installed automatically via pipx)
- typer
- pyyaml
- httpx
- whoosh
- numpy
- faiss-cpu (optional fallback)

---

## 2. Install

### 2.1 Install pipx (if not installed)

```bash
python -m pip install --user pipx
python -m pipx ensurepath
```

Restart shell after this.

---

### 2.2 Install coding-agent

```bash
pipx install coding-agent
```

Verify:

```bash
coding-agent --help
```

---

## 3. Install and Setup Ollama

### 3.1 Install Ollama

Download from:

[https://ollama.com](https://ollama.com)

Follow platform installer instructions.

Verify:

```bash
ollama --version
```

---

### 3.2 Start Ollama Server

```bash
ollama serve
```

(Default: [http://localhost:11434](http://localhost:11434))

Keep this running.

---

### 3.3 Pull Required Models

#### Chat model (example)

```bash
ollama pull qwen2.5-coder:7b
```

or

```bash
ollama pull deepseek-coder:6.7b
```

#### Embedding model

```bash
ollama pull nomic-embed-text
```

---

## 4. First-Time Setup (Per Project)

Move into your Git repository:

```bash
cd your-project
```

Ensure Git is initialized:

```bash
git status
```

---

### 4.1 Environment Check

```bash
coding-agent doctor
```

This checks:

* Git
* Ollama
* ripgrep
* Config
* Permissions

---

### 4.2 Build Initial Index

```bash
coding-agent init
```

This builds:

* RepoMap
* Chunk database
* BM25 index
* Vector index (FAISS)

Stored in:

```
~/.coding-agent/cache/<repo_hash>/
```

---

## 5. Basic Usage

---

### 5.1 Ask Questions

```bash
coding-agent ask "Where is user authentication implemented?"
```

```bash
coding-agent ask "Explain the data pipeline design"
```

Uses RAG to search code + docs.

---

### 5.2 Automatic Bug Fix

Run tests and auto-fix:

```bash
coding-agent fix --run "pytest -q"
```

With goal:

```bash
coding-agent fix --run "pytest -q" --goal "All tests must pass"
```

Flutter example:

```bash
coding-agent fix --run "flutter analyze"
```

---

### 5.3 Add New Feature

```bash
coding-agent add "Add CSV export for reports"
```

Agent will:

* Search related code
* Implement feature
* Add/update tests
* Run validation

---

### 5.4 Refactor Code

```bash
coding-agent refactor "Simplify database access layer"
```

Agent will:

* Analyze structure
* Refactor safely
* Verify with tests

---

## 6. Updating Indexes

After modifying code manually:

```bash
coding-agent update
```

Uses git diff for incremental re-indexing.

---

## 7. Project Configuration (Optional)

Create `.agent.yaml` in repo root.

Example:

```yaml
commands:
  test: "pytest -q"
  lint: "ruff check ."
limits:
  max_attempts: 5
  allowlist:
    - pytest
    - ruff
```

Overrides auto-detection.

---

## 8. How It Works (Overview)

1. Detects project type
2. Creates sandbox worktree
3. Runs commands
4. Retrieves context (RAG)
5. Generates unified diff
6. Applies patch safely
7. Re-runs tests
8. Saves logs and summary

Main repository is never modified directly.

---

## 9. Logs and Artifacts

All runs are saved in:

```
~/.coding-agent/cache/<repo_hash>/runs/
```

Each run contains:

* command.txt
* stdout.txt
* stderr.txt
* patch.diff
* summary.md

Useful for auditing and debugging.

---

## 10. Troubleshooting

### Ollama Not Running

```bash
ollama serve
```

### No Models Installed

```bash
ollama pull qwen2.5-coder:7b
ollama pull nomic-embed-text
```

### Command Blocked

Check `.agent.yaml` allowlist.

### Index Corrupted

Delete cache and rebuild:

```bash
rm -rf ~/.coding-agent/cache/<repo_hash>
coding-agent init
```

---

## 11. Security Notes

* Secrets are never indexed.
* `.env` and private keys are ignored.
* Commands are restricted.
* All changes are reversible via Git.

---

## 12. Recommended Workflow

Typical daily workflow:

```bash
git pull
coding-agent update
coding-agent fix --run "pytest -q"
git commit -am "Apply AI fixes"
git push
```

---

END OF README TEMPLATE
