"""Small Gemini client wrapper for the social media scheduler."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class GeminiClient:
    """Minimal wrapper around the Google Gemini SDK.

    The implementation is intentionally small and dependency-light so it can
    be exercised in tests without needing a real API key.
    """

    api_key: str
    model: str = "gemini-2.0-flash"
    client: Optional[Any] = None

    def __post_init__(self) -> None:
        if not self.api_key or not self.api_key.strip():
            raise ValueError("api_key must not be empty")

    def generate_text(self, prompt: str) -> str:
        """Generate text from Gemini for a given prompt."""
        if not prompt or not prompt.strip():
            raise ValueError("prompt must not be empty")

        if self.client is None:
            try:
                from google import genai
            except ImportError as exc:  # pragma: no cover - exercised in fallback path
                raise RuntimeError(
                    "google-genai is not installed. Install requirements.txt to use Gemini."
                ) from exc

            self.client = genai.Client(api_key=self.api_key)

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )
        return response.text
