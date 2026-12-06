from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class AutomationLevel(str, Enum):
    manual = "manual"
    suggest = "suggest"
    auto = "auto"


class UserSettingsBase(BaseModel):
    mailbox_identity: str = Field(default="", min_length=0, max_length=320)
    timezone: str = Field(default="UTC", min_length=1, max_length=64)
    language: str = Field(default="en", min_length=2, max_length=16)
    automation_level: AutomationLevel = Field(default=AutomationLevel.suggest)


class UserSettingsCreate(UserSettingsBase):
    tenant_id: str = Field(min_length=1, max_length=128, pattern=r"^[A-Za-z0-9._:-]+$")


class UserSettingsUpdate(BaseModel):
    mailbox_identity: Optional[str] = Field(default=None, min_length=0, max_length=320)
    timezone: Optional[str] = Field(default=None, min_length=1, max_length=64)
    language: Optional[str] = Field(default=None, min_length=2, max_length=16)
    automation_level: Optional[AutomationLevel] = None


class UserSettings(UserSettingsBase):
    tenant_id: str = Field(min_length=1, max_length=128, pattern=r"^[A-Za-z0-9._:-]+$")
