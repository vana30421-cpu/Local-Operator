# Security model

## Trust boundaries
The local model is untrusted input. Model output is a proposal, never an authorization. Skills and tools are untrusted until validated by the policy layer.

## Defaults
- Read-only system inspection by default.
- No arbitrary PowerShell, CMD, Python, registry, service, firewall, account, or driver changes.
- No elevation by default.
- Destructive operations require a human-readable preview and explicit approval.
- Secrets must not be written to chat history, logs, settings, or Git.
- Network access is opt-in per operation; model inference remains on LM Studio.

## Required safeguards
1. Validate tool name and structured arguments against an allowlist.
2. Show exact target paths/commands and expected effects before approval.
3. Re-check preconditions immediately before execution.
4. Record action, approval, result, timestamp, and errors without secret values.
5. Provide cancellation and timeout for long-running actions.
6. Back up files before modifying them; never promise rollback unless verified.

## Reporting vulnerabilities
Do not publish credentials or personal data in issues. Report security issues privately to the repository owner.
