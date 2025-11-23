import pytest
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch
from src.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

@patch('src.api.routes.users.user_service.create_user')
@patch('src.api.routes.users.get_db')
def test_create_user(mock_get_db, mock_create_user):
    # Mock the database session
    mock_db = AsyncMock()
    mock_get_db.return_value.__aenter__.return_value = mock_db
    mock_get_db.return_value.__aexit__.return_value = None
    
    # Mock the user service response
    mock_user_response = {
        "id": 1,
        "name": "Test User",
        "email": "test@example.com"
    }
    mock_create_user.return_value = mock_user_response
    
    user_data = {
        "name": "Test User",
        "email": "test@example.com"
    }
    
    response = client.post("/api/v1/users/", json=user_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == user_data["name"]
    assert data["email"] == user_data["email"]
    assert "id" in data
