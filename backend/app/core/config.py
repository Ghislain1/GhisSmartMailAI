from __future__ import annotations

import os
from dataclasses import dataclass


def _get_env(name: str, default: str) -> str:
    value = os.getenv(name)
    if value is None or value.strip() == "":
        return default
    return value.strip()


@dataclass(frozen=True)
class SettingsDefaults:
    mailbox_identity: str
    timezone: str
    language: str
    automation_level: str
    settings_store_path: str


def get_defaults() -> SettingsDefaults:
    return SettingsDefaults(
        mailbox_identity=_get_env("OUTLOOK_USER_ID", ""),
        timezone=_get_env("DEFAULT_TIMEZONE", "UTC"),
        language=_get_env("DEFAULT_LANGUAGE", "en"),
        automation_level=_get_env("DEFAULT_AUTOMATION_LEVEL", "suggest"),
        settings_store_path=_get_env(
            "SETTINGS_STORE_PATH",
            os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "settings.json"),
        ),
    )
