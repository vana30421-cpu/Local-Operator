# Architecture

- UI: PySide6 desktop shell.
- LLM: LM Studio OpenAI-compatible local endpoint.
- Memory: SQLite (WAL), local-only.
- Diagnostics: read-only psutil/platform snapshot.
- Policy: default-deny approval gate.
- Skills: isolated capability modules with declared permissions (next milestone).
- Automation: planned adapters for UIA/keyboard/mouse and PowerShell; commands must pass policy and approval.
- Projects: per-project instructions and context (next milestone).

## Execution pipeline
User request -> planner -> validated task plan -> permission check -> approved tool execution -> result verification -> audit -> report.

The model cannot grant itself permissions. UI approval is the authorization source.
