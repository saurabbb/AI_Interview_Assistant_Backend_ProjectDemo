import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "DocuChat AI" in response.json()["message"]

def test_chat_message():
    response = client.post("/api/v1/chat/message", json={
        "message": "Hello",
        "session_id": "test-session",
        "use_rag": False
    })
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
    assert "session_id" in data

def test_book_interview():
    response = client.post("/api/v1/chat/book-interview", json={
        "name": "John Doe",
        "email": "john@example.com",
        "date": "2024-01-15",
        "time": "14:30"
    })
    assert response.status_code == 200
    data = response.json()
    assert "booking_id" in data
    assert data["status"] == "confirmed"