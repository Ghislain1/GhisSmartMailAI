from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def _load_dotenv() -> None:
    candidates = [
        Path.cwd() / ".env",
        Path(__file__).resolve().parents[3] / ".env",
        Path(__file__).resolve().parents[2] / ".env",
    ]
    for path in candidates:
        if not path.is_file():
            continue
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            if not key or key in os.environ:
                continue
            value = value.strip().strip('"').strip("'")
            os.environ[key] = value
        break


_load_dotenv()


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
            str(Path(__file__).resolve().parents[2] / "data" / "settings.json"),
        ),
    )


def get_cors_origins() -> list[str]:
    raw = _get_env("CORS_ORIGINS", "http://localhost:5173,http://localhost:3000")
    return [origin.strip() for origin in raw.split(",") if origin.strip()]
