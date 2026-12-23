from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class MailCategory(str, Enum):
    action_required = "action-required"
    info = "info"
    newsletter = "newsletter"
    spam = "spam"
    meeting = "meeting"


class MailPriority(str, Enum):
    high = "high"
    medium = "medium"
    low = "low"


class Mail(BaseModel):
    id: str
    sender: str
    subject: str
    preview: str
    received_at: str
    category: MailCategory
    priority: MailPriority
    unread: bool = True


class MailListResponse(BaseModel):
    items: list[Mail]
    total: int
    page: int
    page_size: int
