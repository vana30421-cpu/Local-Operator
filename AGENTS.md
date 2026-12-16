# Agent instructions

- Keep the local model local: use LM Studio OpenAI-compatible endpoint; never silently switch to a cloud LLM or Ollama.
- Target low resource use on Intel N150 / 16 GB RAM.
- Read README.md, SECURITY.md and docs/ARCHITECTURE.md before changing core behavior.
- Keep system actions behind operator/actions/approval.py. Default deny for destructive or privileged actions.
- Never run arbitrary model-generated shell commands without explicit user approval.
- Never store API keys, passwords, tokens, cookies, or private credentials in SQLite, logs, or repository.
- Add tests for every new capability. Prefer read-only diagnostics.
- Keep UI responsive; long-running work belongs in QThread/worker abstractions.
- Do not claim Windows functionality is tested unless run on Windows.
