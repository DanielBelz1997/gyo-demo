from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
AUTH = {"Authorization": "Bearer demo-token"}


def test_list_invoices_requires_login():
    assert client.get("/api/invoices").status_code == 401


def test_list_invoices():
    response = client.get("/api/invoices", headers=AUTH)

    assert response.status_code == 200
    assert response.json()[0]["notes"] == "first order"


def test_get_invoice():
    assert client.get("/api/invoices/1", headers=AUTH).status_code == 200


def test_void_needs_admin():
    assert client.post("/api/invoices/1/void", headers=AUTH).status_code == 403


def test_delete_needs_admin():
    assert client.delete("/api/invoices/1", headers=AUTH).status_code == 403
