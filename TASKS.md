# TASKS — source of truth

## M0 — Desktop foundation
- [x] Windows desktop shell (PySide6)
- [x] LM Studio local chat endpoint
- [x] SQLite conversation history and persistent endpoint/model settings
- [x] Read-only CPU/RAM/disk/OS snapshot
- [x] Default-deny approval policy primitive
- [x] Skill manifest registry
- [x] GitHub Actions pytest workflow
- [ ] Verify runtime on the target Windows laptop

## M1 — Safe operator core
- [ ] Task planner: plan -> steps -> execution state -> verification -> final report
- [ ] Task queue, cancellation, retries, timeouts
- [ ] Explicit approval dialog with exact command/path preview
- [ ] Audit viewer and export
- [ ] Project profiles and per-project instructions
- [ ] Settings UI persisted and validated

## M2 — Windows control
- [ ] Read-only process/service/startup inventory
- [ ] GUI automation adapter (Windows UI Automation)
- [ ] Screenshot capture and local vision pipeline
- [ ] Keyboard/mouse actions with user-visible preview
- [ ] PowerShell execution broker with strict allowlist and approval
- [ ] User/admin context awareness; never silently elevate

## M3 — Maintenance and recovery
- [ ] Disk cleanup preview and safe cleanup
- [ ] Health checks and integrity checks
- [ ] Restore point creation where Windows supports it
- [ ] Backup/restore workflows with verification
- [ ] Rollback only for operations with tested recovery procedure

## M4 — Developer workflows
- [ ] Git repository discovery and project workspace
- [ ] Code edit/test/review loop
- [ ] GitHub branches, commits, PRs and CI status
- [ ] BOTFACTORY project profile and repository rules
- [ ] Cloudflare integration through explicit connected tools
- [ ] Staging deploy workflow; production always requires explicit approval

## M5 — Product quality
- [ ] Resource budget and background mode toggle
- [ ] Persistent long-term memory with user controls
- [ ] Skills manager, install/uninstall approval
- [ ] Windows packaging, signed installer and update channel
- [ ] Windows integration tests and security review
