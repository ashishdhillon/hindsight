"""Shared LIKE/ILIKE wildcard escaping helper."""

from __future__ import annotations

LIKE_ESCAPE_CHAR = "!"


def escape_like_literal(value: str) -> str:
    """Escape LIKE wildcards using ``!`` so callers match literal text.

    Matches the convention in ``documents.py``: ``!`` needs no quoting in
    PostgreSQL or SQLite/Oracle SQL dialects.
    """
    return value.replace("!", "!!").replace("%", "!%").replace("_", "!_")
