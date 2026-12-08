import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def activity_name(monkeypatch):
    name = "Test Activity"
    monkeypatch.setitem(
        activities,
        name,
        {
            "description": "Test",
            "schedule": "Test",
            "max_participants": 3,
            "participants": ["first+tag@example.com", "second@example.com"],
        },
    )
    return name


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client
