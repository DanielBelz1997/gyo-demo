from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
AUTH = {"Authorization": "Bearer demo-token"}


def test_list_teams():
    assert client.get("/api/teams", headers=AUTH).status_code == 200


def test_create_team_needs_admin():
    assert client.post("/api/teams", json={"name": "Ops"}, headers=AUTH).status_code == 403


def test_team_invoices():
    response = client.get("/api/teams/1/invoices", headers=AUTH)

    assert response.status_code == 200
    assert response.json()[0]["billing_email"] == "a@example.com"
