from __future__ import annotations

from fastapi import APIRouter, HTTPException, Response

from app.models.settings import UserSettings, UserSettingsCreate, UserSettingsUpdate
from app.services import settings_store

router = APIRouter(prefix="/settings", tags=["settings"])


@router.get("", response_model=list[UserSettings])
def list_settings() -> list[UserSettings]:
    return settings_store.list_settings()


@router.get("/{tenant_id}", response_model=UserSettings)
def get_settings(tenant_id: str) -> UserSettings:
    return settings_store.get_settings(tenant_id)


@router.post("", response_model=UserSettings, status_code=201)
def create_settings(payload: UserSettingsCreate) -> UserSettings:
    try:
        return settings_store.create_settings(payload)
    except KeyError:
        raise HTTPException(status_code=409, detail="Settings for tenant already exist")


@router.put("/{tenant_id}", response_model=UserSettings)
def put_settings(tenant_id: str, payload: UserSettingsUpdate) -> UserSettings:
    return settings_store.upsert_settings(tenant_id, payload)


@router.delete("/{tenant_id}", status_code=204)
def delete_settings(tenant_id: str) -> Response:
    deleted = settings_store.delete_settings(tenant_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Settings not found")
    return Response(status_code=204)
