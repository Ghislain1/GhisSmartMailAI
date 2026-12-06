from __future__ import annotations

import json
import os
from threading import Lock
from typing import Dict

from app.core.config import get_defaults
from app.models.settings import AutomationLevel, UserSettings, UserSettingsCreate, UserSettingsUpdate

_lock = Lock()


def _store_path() -> str:
    return get_defaults().settings_store_path


def _ensure_store() -> None:
    path = _store_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump({}, f)


def _read_all() -> Dict[str, dict]:
    _ensure_store()
    with open(_store_path(), "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        return {}
    return data


def _write_all(data: Dict[str, dict]) -> None:
    _ensure_store()
    path = _store_path()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    os.replace(tmp, path)


def _defaults_for(tenant_id: str) -> UserSettings:
    d = get_defaults()
    # mailbox_identity default: env OUTLOOK_USER_ID, but allow per-tenant override; if empty keep empty
    mailbox = d.mailbox_identity
    return UserSettings(
        tenant_id=tenant_id,
        mailbox_identity=mailbox,
        timezone=d.timezone,
        language=d.language,
        automation_level=AutomationLevel(d.automation_level),
    )


def list_settings() -> list[UserSettings]:
    with _lock:
        data = _read_all()
        return [UserSettings(**v) for v in data.values()]


def get_settings(tenant_id: str) -> UserSettings:
    with _lock:
        data = _read_all()
        if tenant_id in data:
            return UserSettings(**data[tenant_id])
        # apply defaults from .env when not yet stored
        return _defaults_for(tenant_id)


def create_settings(payload: UserSettingsCreate) -> UserSettings:
    with _lock:
        data = _read_all()
        if payload.tenant_id in data:
            raise KeyError("exists")
        settings = UserSettings(**payload.model_dump())
        data[payload.tenant_id] = settings.model_dump()
        _write_all(data)
        return settings


def upsert_settings(tenant_id: str, payload: UserSettingsUpdate) -> UserSettings:
    with _lock:
        data = _read_all()
        base = UserSettings(**data[tenant_id]) if tenant_id in data else _defaults_for(tenant_id)
        updates = payload.model_dump(exclude_unset=True)
        merged = base.model_dump()
        merged.update(updates)
        merged["tenant_id"] = tenant_id
        settings = UserSettings(**merged)
        data[tenant_id] = settings.model_dump()
        _write_all(data)
        return settings


def delete_settings(tenant_id: str) -> bool:
    with _lock:
        data = _read_all()
        if tenant_id not in data:
            return False
        del data[tenant_id]
        _write_all(data)
        return True
