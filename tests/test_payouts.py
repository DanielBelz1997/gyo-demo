from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
AUTH = {"Authorization": "Bearer demo-token"}


def test_list_payouts_requires_login():
    assert client.get("/api/payouts").status_code == 401


def test_cancel_needs_admin():
    assert client.post("/api/payouts/1/cancel", headers=AUTH).status_code == 403
