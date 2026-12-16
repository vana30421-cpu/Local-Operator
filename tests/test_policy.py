import pytest
from operator_app.approval import Policy, ProposedAction, ApprovalRequired

def test_read_only_snapshot_allowed():
    assert Policy().authorize_read("system.snapshot")

def test_unknown_action_not_allowed():
    assert not Policy().authorize_read("system.delete")

def test_high_risk_requires_approval():
    with pytest.raises(ApprovalRequired):
        Policy().require_approval(ProposedAction("system.change", "Change system setting"))
