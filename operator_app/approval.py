from __future__ import annotations
from dataclasses import dataclass

@dataclass
class ProposedAction:
    name: str
    description: str
    risk: str = "high"
    command: str | None = None

class ApprovalRequired(PermissionError):
    pass

class Policy:
    """Default-deny gate. UI must obtain explicit approval before execute()."""
    SAFE_READ_ONLY = {"system.snapshot"}

    def authorize_read(self, action_name: str) -> bool:
        return action_name in self.SAFE_READ_ONLY

    def require_approval(self, action: ProposedAction, approved: bool = False):
        if not approved:
            raise ApprovalRequired(f"Explicit approval required: {action.description}")
