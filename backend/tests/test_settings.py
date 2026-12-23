from fastapi.testclient import TestClient

from app.main import app


def test_settings_crud_and_defaults(tmp_path, monkeypatch):
    monkeypatch.setenv("DEFAULT_TIMEZONE", "Europe/Berlin")
    monkeypatch.setenv("DEFAULT_LANGUAGE", "de")
    monkeypatch.setenv("DEFAULT_AUTOMATION_LEVEL", "manual")
    monkeypatch.setenv("OUTLOOK_USER_ID", "u@example.com")
    monkeypatch.setenv("SETTINGS_STORE_PATH", str(tmp_path / "settings.json"))

    # reload modules to pick up env-backed defaults in this process
    import importlib, app.core.config as cfg, app.models.settings as ms, app.services.settings_store as ss, app.api.settings as api, app.main as main
    importlib.reload(cfg)
    importlib.reload(ms)
    importlib.reload(ss)
    importlib.reload(api)
    importlib.reload(main)

    client = TestClient(main.app)

    # defaults when not stored
    r = client.get("/settings/tenant1")
    assert r.status_code == 200
    body = r.json()
    assert body["tenant_id"] == "tenant1"
    assert body["mailbox_identity"] == "u@example.com"
    assert body["timezone"] == "Europe/Berlin"
    assert body["language"] == "de"
    assert body["automation_level"] == "manual"

    # create
    r = client.post("/settings", json={"tenant_id": "tenant1", "timezone": "UTC"})
    assert r.status_code == 201
    assert r.json()["timezone"] == "UTC"
    assert r.json()["language"] == "de"  # default applied

    # list/get
    assert len(client.get("/settings").json()) == 1
    assert client.get("/settings/tenant1").json()["timezone"] == "UTC"

    # update (upsert/put)
    r = client.put("/settings/tenant1", json={"automation_level": "auto"})
    assert r.status_code == 200
    assert r.json()["automation_level"] == "auto"

    # validation
    r = client.post("/settings", json={"tenant_id": "bad space", "timezone": "UTC"})
    assert r.status_code == 422
    r = client.put("/settings/tenant1", json={"automation_level": "nope"})
    assert r.status_code == 422

    # delete
    r = client.delete("/settings/tenant1")
    assert r.status_code == 204
    assert client.get("/settings").json() == []
