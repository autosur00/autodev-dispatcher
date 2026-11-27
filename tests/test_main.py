from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"

def test_generate_leads_valid():
    payload = {"industry": "FinTech", "target_role": "CTO"}
    response = client.post("/api/v1/generate-leads", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert data["leads_generated"] > 0
    assert "FinTech" in data["pitch_template"]

def test_generate_leads_invalid():
    payload = {"industry": "", "target_role": "CEO"}
    response = client.post("/api/v1/generate-leads", json=payload)
    assert response.status_code == 400
