from starlette.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_predict_country():
    resp = client.get("/predict?country=IN")
    assert resp.status_code == 200
    assert "prediction" in resp.json()

def test_predict_all():
    resp = client.get("/predict_all")
    assert resp.status_code == 200
    assert "predictions" in resp.json()
