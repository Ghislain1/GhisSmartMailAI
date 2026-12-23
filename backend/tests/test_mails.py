from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_list_mails_default():
    r = client.get("/api/mails")
    assert r.status_code == 200
    body = r.json()
    assert body["total"] == 12
    assert body["page"] == 1
    assert body["page_size"] == 10
    assert len(body["items"]) == 10
    first = body["items"][0]
    for key in ("id", "sender", "subject", "preview", "received_at", "category", "priority", "unread"):
        assert key in first
    # default sort: received_at desc
    assert body["items"][0]["id"] == "m-001"


def test_list_mails_pagination_and_sort():
    r = client.get("/api/mails", params={"page": 2, "page_size": 5, "sort_by": "sender", "sort_dir": "asc"})
    assert r.status_code == 200
    body = r.json()
    assert body["page"] == 2
    assert body["page_size"] == 5
    assert len(body["items"]) == 5
    senders = [m["sender"] for m in body["items"]]
    assert senders == sorted(senders)


def test_list_mails_validation():
    r = client.get("/api/mails", params={"sort_by": "nope"})
    assert r.status_code == 422

def test_sync_mails():
    r = client.post("/api/mails/sync")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["total"] == 12
    assert "synced_at" in body
