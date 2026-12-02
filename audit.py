"""Minimal audit log. In production this writes to the regulatory audit store."""
from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class AuditEvent:
    at: datetime
    action: str
    account_id: str
    amount_agorot: int
    outcome: str  # "SUCCESS" or an ErrorCode value
    details: dict = field(default_factory=dict)


_events: list[AuditEvent] = []


def log_event(
    at: datetime,
    action: str,
    account_id: str,
    amount_agorot: int,
    outcome: str,
    **details: object,
) -> None:
    _events.append(AuditEvent(at, action, account_id, amount_agorot, outcome, dict(details)))


def events() -> list[AuditEvent]:
    return list(_events)


def clear() -> None:
    _events.clear()
