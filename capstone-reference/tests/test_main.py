from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Legacy Capstone" in response.text


def test_roster_endpoint():
    response = client.get("/roster")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    # Check that our mock students are rendered
    assert "Alice Johnson" in response.text
    assert "Bob Smith" in response.text
