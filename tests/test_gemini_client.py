import pytest

from agents.gemini_client import GeminiClient


class FakeResponse:
    def __init__(self, text: str):
        self.text = text


class FakeModels:
    def __init__(self, response_text: str):
        self.response_text = response_text

    def generate_content(self, *, model: str, contents: str):
        assert model == "gemini-2.0-flash"
        assert contents == "Summarize this"
        return FakeResponse(self.response_text)


class FakeClient:
    def __init__(self, response_text: str):
        self.models = FakeModels(response_text)


def test_generate_text_returns_text_from_client():
    client = GeminiClient(
        api_key="test-key",
        model="gemini-2.0-flash",
        client=FakeClient("Hello from Gemini"),
    )

    response = client.generate_text("Summarize this")

    assert response == "Hello from Gemini"


def test_generate_text_rejects_empty_prompt():
    client = GeminiClient(api_key="test-key", client=FakeClient("unused"))

    with pytest.raises(ValueError, match="prompt"):
        client.generate_text("   ")
