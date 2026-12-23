from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, Query

from app.models.mail import MailListResponse
from app.services import mail_store

router = APIRouter(prefix="/mails", tags=["mails"])


@router.get("", response_model=MailListResponse)
def list_mails(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
    sort_by: Literal["received_at", "sender", "subject", "priority", "category"] = "received_at",
    sort_dir: Literal["asc", "desc"] = "desc",
) -> MailListResponse:
    return mail_store.list_mails(page=page, page_size=page_size, sort_by=sort_by, sort_dir=sort_dir)


@router.post("/sync")
def sync_mails() -> dict:
    return mail_store.sync_mails()
