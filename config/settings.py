"""Application settings for the Social Media Scheduler project.

This module is the **single source of truth** for all runtime configuration,
as required by CONSTITUTION.md §9 (Configuration Management) and
Principle 1 (Single Source of Truth).

Configuration values are loaded exclusively from the ``.env`` file located
at the project root.  No secret may be hard-coded here (CONSTITUTION.md §11).

Usage::

    from config.settings import settings

    print(settings.environment)   # "development"
    print(settings.log_level)     # "INFO"

Typical .env::

    ENVIRONMENT=development
    LOG_LEVEL=INFO
    GEMINI_API_KEY=your_gemini_api_key_here
"""

from __future__ import annotations

from typing import Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# ---------------------------------------------------------------------------
# Type aliases
# ---------------------------------------------------------------------------

EnvironmentName = Literal["development", "testing", "staging", "production"]
"""Valid deployment environments as defined in CONSTITUTION.md §16."""

LogLevelName = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
"""Standard Python logging level names."""


# ---------------------------------------------------------------------------
# Settings model
# ---------------------------------------------------------------------------


class Settings(BaseSettings):
    """Validated, type-safe application configuration.

    All values are read from the ``.env`` file (or actual environment
    variables).  Pydantic-settings validates every field before the
    singleton is created, so invalid configuration fails fast at startup
    rather than at runtime (CONSTITUTION.md §6 — Fail Safely).

    Attributes:
        environment: The current deployment stage.  Controls behaviour such
            as debug output and feature flags.  Must be one of
            ``development``, ``testing``, ``staging``, or ``production``.
        log_level: Python logging level that will be applied project-wide.
            Must be one of ``DEBUG``, ``INFO``, ``WARNING``, ``ERROR``, or
            ``CRITICAL``.
        gemini_api_key: Google Gemini API key used by the AI News Research
            Agent.  Stored as a :class:`~pydantic.SecretStr` so that its
            value is never printed in logs or tracebacks
            (CONSTITUTION.md §11 — Security Policy).
    """

    model_config = SettingsConfigDict(
        # Load from .env at the project root (one level above config/).
        env_file=".env",
        # Honour UTF-8 encoding in the .env file.
        env_file_encoding="utf-8",
        # Ignore unknown env vars; avoids noise from unrelated OS variables.
        extra="ignore",
        # Make the model immutable after construction — guards against
        # accidental mutation of global settings at runtime.
        frozen=True,
        # Case-insensitive env-var matching (ENVIRONMENT == environment).
        case_sensitive=False,
    )

    # ------------------------------------------------------------------
    # Fields
    # ------------------------------------------------------------------

    environment: EnvironmentName = Field(
        default="development",
        description=(
            "Deployment stage. "
            "One of: development, testing, staging, production. "
            "See CONSTITUTION.md §16."
        ),
    )

    log_level: LogLevelName = Field(
        default="INFO",
        description=(
            "Python logging level applied project-wide. "
            "One of: DEBUG, INFO, WARNING, ERROR, CRITICAL."
        ),
    )

    gemini_api_key: SecretStr = Field(
        ...,  # Required — no default; startup fails cleanly if absent.
        description=(
            "Google Gemini API key for the AI News Research Agent. "
            "Stored as SecretStr — never logged or printed. "
            "See CONSTITUTION.md §11."
        ),
    )

    # ------------------------------------------------------------------
    # Validators
    # ------------------------------------------------------------------

    @field_validator("gemini_api_key", mode="before")
    @classmethod
    def gemini_api_key_must_not_be_placeholder(cls, value: object) -> object:
        """Reject placeholder values that were never replaced.

        Args:
            value: The raw value read from the environment / .env file.

        Returns:
            The original ``value`` when it passes validation.

        Raises:
            ValueError: If the value matches the known placeholder string
                ``your_gemini_api_key_here``.
        """
        placeholder = "your_gemini_api_key_here"
        if isinstance(value, str) and value.strip().lower() == placeholder:
            raise ValueError(
                "GEMINI_API_KEY is still set to the placeholder value "
                f"'{placeholder}'. Replace it with a real API key in .env."
            )
        return value

    # ------------------------------------------------------------------
    # Convenience properties (read-only, no side effects)
    # ------------------------------------------------------------------

    @property
    def is_production(self) -> bool:
        """Return ``True`` when running in the production environment.

        Returns:
            ``True`` if :attr:`environment` equals ``"production"``,
            ``False`` otherwise.
        """
        return self.environment == "production"

    @property
    def is_development(self) -> bool:
        """Return ``True`` when running in the development environment.

        Returns:
            ``True`` if :attr:`environment` equals ``"development"``,
            ``False`` otherwise.
        """
        return self.environment == "development"

    def __repr__(self) -> str:
        """Return a safe string representation that never leaks secrets.

        Returns:
            A string showing non-sensitive field values only.
        """
        return (
            f"Settings("
            f"environment={self.environment!r}, "
            f"log_level={self.log_level!r}, "
            f"gemini_api_key=SecretStr('**********')"
            f")"
        )


# ---------------------------------------------------------------------------
# Singleton
# ---------------------------------------------------------------------------

settings: Settings = Settings()
"""Module-level singleton — import this throughout the project.

Constructing :class:`Settings` once at module import time guarantees that
configuration is validated exactly once at startup and that all modules
share identical values (CONSTITUTION.md Principle 1 — Single Source of
Truth).

Example::

    from config.settings import settings

    api_key = settings.gemini_api_key.get_secret_value()
    if settings.is_production:
        ...
"""
