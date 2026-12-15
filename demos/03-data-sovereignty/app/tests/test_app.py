import importlib.util
from pathlib import Path

import pytest

APP_PATH = Path(__file__).resolve().parents[1] / "app.py"

spec = importlib.util.spec_from_file_location(
    "kestrel_app", APP_PATH
)

chatbot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chatbot)


@pytest.fixture
def client():
    chatbot.app.config["TESTING"] = True
    return chatbot.app.test_client()


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_homepage(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Kestrel AI Assistant" in response.data


def test_valid_message(client, monkeypatch):

    monkeypatch.setattr(
        chatbot,
        "ask_model",
        lambda message: "Mocked AI response"
    )

    response = client.post(
        "/chat",
        json={"message": "Explain credit risk"}
    )

    assert response.status_code == 200
    assert response.json["reply"] == "Mocked AI response"


def test_empty_message(client):
    response = client.post(
        "/chat",
        json={"message": ""}
    )

    assert response.status_code == 400


def test_message_too_long(client):
    response = client.post(
        "/chat",
        json={"message": "a" * 4001}
    )

    assert response.status_code == 400


def test_ai_service_failure(client, monkeypatch):

    def mock_failure(message):
        raise TimeoutError("Simulated inference timeout")

    monkeypatch.setattr(
        chatbot,
        "ask_model",
        mock_failure
    )

    response = client.post(
        "/chat",
        json={"message": "Explain Azure"}
    )

    assert response.status_code == 502
    assert response.json["error"] == "AI service unavailable"
