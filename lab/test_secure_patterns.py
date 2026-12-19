"""Local-only tests for the defensive examples in secure_patterns.py."""

import sqlite3
import unittest

from secure_patterns import (
    csrf_token_valid,
    note_for_owner,
    render_note_title,
    search_notes,
    security_headers,
)


class SecurePatternTests(unittest.TestCase):
    def test_html_title_is_encoded_as_text(self) -> None:
        rendered = render_note_title('<script>lab-marker</script> "title"')
        self.assertEqual(
            rendered,
            "<h2>&lt;script&gt;lab-marker&lt;/script&gt; &quot;title&quot;</h2>",
        )

    def test_sql_search_treats_input_as_literal_data(self) -> None:
        connection = sqlite3.connect(":memory:")
        try:
            connection.execute(
                "CREATE TABLE notes (id INTEGER PRIMARY KEY, title TEXT NOT NULL)"
            )
            connection.executemany(
                "INSERT INTO notes (title) VALUES (?)",
                [("Study plan",), ("Reading list",)],
            )
            self.assertEqual(search_notes(connection, "Study"), [(1, "Study plan")])
            self.assertEqual(search_notes(connection, "' OR 1=1 --"), [])
        finally:
            connection.close()

    def test_note_is_returned_only_to_its_owner(self) -> None:
        notes = {
            12: {"owner_id": 7, "title": "Synthetic note"},
        }
        self.assertEqual(note_for_owner(notes, 12, 7), notes[12])
        self.assertIsNone(note_for_owner(notes, 12, 8))
        self.assertIsNone(note_for_owner(notes, 99, 7))

    def test_csrf_token_requires_a_matching_nonempty_value(self) -> None:
        self.assertTrue(csrf_token_valid("session-token", "session-token"))
        self.assertFalse(csrf_token_valid("session-token", "other-token"))
        self.assertFalse(csrf_token_valid("session-token", None))
        self.assertFalse(csrf_token_valid(None, "session-token"))

    def test_example_security_headers_are_present(self) -> None:
        headers = security_headers()
        self.assertIn("default-src 'self'", headers["Content-Security-Policy"])
        self.assertEqual(headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(
            headers["Referrer-Policy"], "strict-origin-when-cross-origin"
        )
        self.assertEqual(headers["X-Frame-Options"], "DENY")


if __name__ == "__main__":
    unittest.main()
