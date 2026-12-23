from __future__ import annotations

from datetime import datetime, timedelta, timezone

from app.models.mail import Mail, MailCategory, MailListResponse, MailPriority

_NOW = datetime(2026, 1, 15, 10, 30, tzinfo=timezone.utc)

def _seed() -> list[Mail]:
    return [
        Mail(id="m-001", sender="Alice Martin <alice@contoso.com>", subject="Q1 budget approval needed",
             preview="Please review the attached Q1 budget and approve by Friday so we can proceed with...",
             received_at=(_NOW - timedelta(minutes=12)).isoformat(), category=MailCategory.action_required,
             priority=MailPriority.high, unread=True),
        Mail(id="m-002", sender="Bob Keller <bob@contoso.com>", subject="Team sync moved to 14:00",
             preview="Today's team sync has been moved to 14:00 in room B12. Agenda stays the same.",
             received_at=(_NOW - timedelta(hours=1, minutes=5)).isoformat(), category=MailCategory.meeting,
             priority=MailPriority.medium, unread=True),
        Mail(id="m-003", sender="IT Service Desk <it@contoso.com>", subject="Password expires in 3 days",
             preview="Your corporate password will expire soon. Reset it before the deadline to avoid...",
             received_at=(_NOW - timedelta(hours=3)).isoformat(), category=MailCategory.action_required,
             priority=MailPriority.high, unread=False),
        Mail(id="m-004", sender="Carla Nguyen <carla@partner.io>", subject="RE: Contract draft feedback",
             preview="Thanks for the notes. I have incorporated the changes in section 3 and 5, see attached.",
             received_at=(_NOW - timedelta(hours=5, minutes=20)).isoformat(), category=MailCategory.info,
             priority=MailPriority.medium, unread=False),
        Mail(id="m-005", sender="Newsletter <news@techdigest.example>", subject="Your weekly tech digest",
             preview="This week: AI agents in the enterprise, new Graph API features, and more reads...",
             received_at=(_NOW - timedelta(days=1, hours=2)).isoformat(), category=MailCategory.newsletter,
             priority=MailPriority.low, unread=False),
        Mail(id="m-006", sender="David Singh <david@contoso.com>", subject="Customer escalation: ACME Corp",
             preview="ACME reported a blocking issue on the production export. They need an ETA today.",
             received_at=(_NOW - timedelta(days=1, hours=6)).isoformat(), category=MailCategory.action_required,
             priority=MailPriority.high, unread=True),
        Mail(id="m-007", sender="HR <hr@contoso.com>", subject="Reminder: benefits enrollment closes",
             preview="Benefits enrollment for this year closes on the 20th. Please submit your selection...",
             received_at=(_NOW - timedelta(days=2, hours=1)).isoformat(), category=MailCategory.info,
             priority=MailPriority.medium, unread=False),
        Mail(id="m-008", sender="Security <noreply@secure-alerts.example>", subject="Verify your account now",
             preview="Unusual sign-in detected. Click here immediately to verify your account details...",
             received_at=(_NOW - timedelta(days=2, hours=5)).isoformat(), category=MailCategory.spam,
             priority=MailPriority.low, unread=False),
        Mail(id="m-009", sender="Eva Fischer <eva@contoso.com>", subject="1:1 agenda for tomorrow",
             preview="Here are the points I would like to cover in our 1:1 tomorrow morning...",
             received_at=(_NOW - timedelta(days=3, hours=4)).isoformat(), category=MailCategory.meeting,
             priority=MailPriority.low, unread=False),
        Mail(id="m-010", sender="Finance <finance@contoso.com>", subject="Invoice #4821 ready for review",
             preview="Invoice #4821 from VendorX is ready for your review and approval in the portal.",
             received_at=(_NOW - timedelta(days=4, hours=2)).isoformat(), category=MailCategory.action_required,
             priority=MailPriority.medium, unread=False),
        Mail(id="m-011", sender="Product Updates <product@contoso.com>", subject="Release notes: v2.4",
             preview="Version 2.4 ships with improved search, new filters, and several bug fixes.",
             received_at=(_NOW - timedelta(days=5, hours=3)).isoformat(), category=MailCategory.info,
             priority=MailPriority.low, unread=False),
        Mail(id="m-012", sender="Lena Park <lena@contoso.com>", subject="Draft agenda: steering committee",
             preview="Please find the draft agenda for next week's steering committee. Comments welcome.",
             received_at=(_NOW - timedelta(days=6, hours=1)).isoformat(), category=MailCategory.meeting,
             priority=MailPriority.medium, unread=False),
    ]

_STORE: list[Mail] = _seed()
_LAST_SYNC: str | None = None

_SORT_KEYS = {
    "received_at": lambda m: m.received_at,
    "sender": lambda m: m.sender.lower(),
    "subject": lambda m: m.subject.lower(),
    "priority": lambda m: {"high": 0, "medium": 1, "low": 2}[m.priority.value],
    "category": lambda m: m.category.value,
}


def list_mails(page: int = 1, page_size: int = 10, sort_by: str = "received_at", sort_dir: str = "desc") -> MailListResponse:
    key = _SORT_KEYS.get(sort_by, _SORT_KEYS["received_at"])
    reverse = sort_dir != "asc"
    ordered = sorted(_STORE, key=key, reverse=reverse)
    total = len(ordered)
    start = (page - 1) * page_size
    items = ordered[start : start + page_size]
    return MailListResponse(items=items, total=total, page=page, page_size=page_size)


def sync_mails() -> dict:
    """Simulate an idempotent sync from Outlook; adds any missing seeded mails."""
    global _LAST_SYNC
    existing = {m.id for m in _STORE}
    added = 0
    for m in _seed():
        if m.id not in existing:
            _STORE.append(m)
            existing.add(m.id)
            added += 1
    _LAST_SYNC = datetime.now(timezone.utc).isoformat()
    return {"status": "ok", "added": added, "total": len(_STORE), "synced_at": _LAST_SYNC}


def last_sync() -> str | None:
    return _LAST_SYNC
