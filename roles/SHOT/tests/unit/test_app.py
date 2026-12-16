import pytest

from fastapi.testclient import TestClient

from src.app import app
from src.app import add_message, DEFAULT_MESSAGE


@pytest.fixture
def api_client() -> TestClient:
    return TestClient(app)


def test_add_message() -> None:
    test_message = "test message"

    assert add_message({}, test_message) == {"message": test_message}
    assert add_message({"response_code": 200}, test_message) == {
        "response_code": 200,
        "message": test_message
    }


def test_root_call(api_client: TestClient) -> None:
    response = api_client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hi from Bitwarden!"}


def test_custom_call(monkeypatch, api_client: TestClient) -> None:
    monkeypatch.setenv("BW_MESSAGE", "hey")

    response = api_client.get("/custom")
    assert response.status_code == 200
    assert response.json() == {"message": "hey"}


def test_custom_call_without_message(monkeypatch, api_client: TestClient) -> None:
    monkeypatch.delenv("BW_MESSAGE", raising=False)

    response = api_client.get("/custom")
    assert response.status_code == 200
    assert response.json() == {"message": DEFAULT_MESSAGE}


def test_version_call(api_client: TestClient) -> None:
    response = api_client.get("/version")
    assert response.status_code == 200
    assert response.json()["version"] == "0.1.0"
