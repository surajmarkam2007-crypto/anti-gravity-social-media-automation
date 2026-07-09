"""Centralised logging configuration for the Social Media Scheduler.

This module is the **single source of truth** for logger creation across
the entire project (CONSTITUTION.md Principle 1).  It reads ``LOG_LEVEL``
from :pymod:`config.settings` and configures every logger with a uniform
console formatter.

Usage::

    from utils.logger import get_logger

    logger = get_logger(__name__)
    logger.info("Research agent started.")
"""

from __future__ import annotations

import logging
import sys

from config.settings import settings

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

_LOG_FORMAT: str = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
"""Consistent log format applied to every handler created by this module."""

_DATE_FORMAT: str = "%Y-%m-%d %H:%M:%S"
"""ISO-style date format for log timestamps."""


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _resolve_log_level() -> int:
    """Convert the ``LOG_LEVEL`` string from settings to a ``logging`` int.

    Returns:
        The numeric logging level (e.g. ``logging.INFO``).

    Raises:
        ValueError: If the configured level string cannot be mapped.
    """
    level: int | str = logging.getLevelName(settings.log_level)
    if isinstance(level, int):
        return level
    # getLevelName returns "Level <X>" for unknown names in older Pythons.
    raise ValueError(
        f"Invalid LOG_LEVEL '{settings.log_level}' in configuration. "
        "Expected one of: DEBUG, INFO, WARNING, ERROR, CRITICAL."
    )


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def get_logger(name: str) -> logging.Logger:
    """Return a configured :class:`logging.Logger` for the given *name*.

    The logger is created with:

    * A ``StreamHandler`` writing to **stderr** (console only).
    * The project-wide ``LOG_LEVEL`` read from :pymod:`config.settings`.
    * A uniform formatter:
      ``%(asctime)s | %(levelname)s | %(name)s | %(message)s``

    Calling this function multiple times with the same *name* is safe —
    handlers are attached only once to prevent duplicate log lines.

    Args:
        name: Logger name.  Pass ``__name__`` from the calling module so
            that log output automatically includes the fully-qualified
            module path (e.g. ``agents.research``).

    Returns:
        A fully configured :class:`logging.Logger` instance.

    Example::

        from utils.logger import get_logger

        logger = get_logger(__name__)
        logger.info("Pipeline stage complete.")
        logger.error("API call failed: %s", error)
    """
    logger: logging.Logger = logging.getLogger(name)

    # ---- Guard: prevent duplicate handlers on repeated calls ------------
    if logger.handlers:
        return logger

    # ---- Level -----------------------------------------------------------
    level: int = _resolve_log_level()
    logger.setLevel(level)

    # ---- Console handler (stderr) ----------------------------------------
    console_handler: logging.StreamHandler = logging.StreamHandler(stream=sys.stderr)  # type: ignore[type-arg]
    console_handler.setLevel(level)

    formatter: logging.Formatter = logging.Formatter(
        fmt=_LOG_FORMAT,
        datefmt=_DATE_FORMAT,
    )
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    # ---- Prevent propagation to root logger to avoid duplicates ----------
    logger.propagate = False

    return logger
