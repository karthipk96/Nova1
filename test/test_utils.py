import pytest
from src.utils.helpers import validate_email, format_response, get_current_timestamp

def test_validate_email():
    assert validate_email("test@example.com") == True
    assert validate_email("invalid-email") == False
    assert validate_email("test@") == False

def test_format_response():
    data = {"key": "value"}
    response = format_response(data, "Test message")
    assert response["message"] == "Test message"
    assert response["data"] == data
    assert "timestamp" in response

def test_get_current_timestamp():
    timestamp = get_current_timestamp()
    assert timestamp is not None
