"""Defensive reference patterns for the offline Web Application Security lab.

These functions are educational examples, not a complete application security
layer. Adapt controls to the framework, database, and output context in use.
"""

from __future__ import annotations

import hmac
import sqlite3
from collections.abc import Mapping
from html import escape
from typing import Any


def render_note_title(title: str) -> str:
    """Render a note title as escaped text inside an HTML heading."""
    return f"<h2>{escape(title, quote=True)}</h2>"


def search_notes(connection: sqlite3.Connection, term: str) -> list[tuple[Any, ...]]:
    """Search note titles with a bound SQL value rather than string building."""
    return connection.execute(
        "SELECT id, title FROM notes WHERE title LIKE ? ORDER BY id",
        (f"%{term}%",),
    ).fetchall()


def note_for_owner(
    notes: Mapping[int, Mapping[str, Any]], note_id: int, actor_id: int
) -> Mapping[str, Any] | None:
    """Return a note only when the requesting user owns it."""
    note = notes.get(note_id)
    if note is None or note.get("owner_id") != actor_id:
        return None
    return note


def csrf_token_valid(expected: str | None, received: str | None) -> bool:
    """Compare a session-bound CSRF token without accepting absent values."""
    if not expected or not received:
        return False
    return hmac.compare_digest(expected, received)


def security_headers() -> dict[str, str]:
    """Return illustrative headers for a small app with same-origin assets."""
    return {
        "Content-Security-Policy": (
            "default-src 'self'; object-src 'none'; base-uri 'self'; "
            "frame-ancestors 'none'"
        ),
        "X-Content-Type-Options": "nosniff",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "X-Frame-Options": "DENY",
    }
