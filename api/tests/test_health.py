"""Test health check endpoint."""

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    """Test that health check endpoint returns healthy status."""
    response = client.get("/api/health")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data
    assert "environment" in data


def test_public_home():
    """Test that public home endpoint returns data."""
    response = client.get("/api/public/home")
    assert response.status_code == 200
    
    data = response.json()
    assert "identity" in data
    assert "name" in data["identity"]
    assert data["identity"]["name"] == "ClassicNative"
