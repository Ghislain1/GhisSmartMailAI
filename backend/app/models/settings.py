from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

from app.core.config import get_defaults


class AutomationLevel(str, Enum):
    manual = "manual"
    suggest = "suggest"
    auto = "auto"


def _default_mailbox() -> str:
    return get_defaults().mailbox_identity


def _default_timezone() -> str:
    return get_defaults().timezone


def _default_language() -> str:
    return get_defaults().language


def _default_automation_level() -> AutomationLevel:
    return AutomationLevel(get_defaults().automation_level)


class UserSettingsBase(BaseModel):
    mailbox_identity: str = Field(default_factory=_default_mailbox, min_length=0, max_length=320)
    timezone: str = Field(default_factory=_default_timezone, min_length=1, max_length=64)
    language: str = Field(default_factory=_default_language, min_length=2, max_length=16)
    automation_level: AutomationLevel = Field(default_factory=_default_automation_level)


class UserSettingsCreate(UserSettingsBase):
    tenant_id: str = Field(min_length=1, max_length=128, pattern=r"^[A-Za-z0-9._:-]+$")


class UserSettingsUpdate(BaseModel):
    mailbox_identity: Optional[str] = Field(default=None, min_length=0, max_length=320)
    timezone: Optional[str] = Field(default=None, min_length=1, max_length=64)
    language: Optional[str] = Field(default=None, min_length=2, max_length=16)
    automation_level: Optional[AutomationLevel] = None


class UserSettings(UserSettingsBase):
    tenant_id: str = Field(min_length=1, max_length=128, pattern=r"^[A-Za-z0-9._:-]+$")
