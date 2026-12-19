# Offline demo walkthrough

This exercise demonstrates defensive patterns without a server or external target. All data is synthetic. SQL tests run against an in-memory SQLite database, and sample attack strings are handled as ordinary test input.

## 1. Confirm the scope

The inspected repository initially had a journal README but no application code. This demo therefore tests reference implementations only. It does not test a production app.

## 2. Run the tests

From the repository root, run:

```bash
python3 --version
python3 -m unittest discover -s lab -v
```

The expected result is five passing tests. The suite uses only Python's standard library.

## 3. Review the secure patterns

Open [`secure_patterns.py`](secure_patterns.py) and inspect these functions:

- `render_note_title` encodes a value for an HTML text context.
- `search_notes` binds the search term as a SQL parameter.
- `note_for_owner` checks ownership before returning a note.
- `csrf_token_valid` compares a session token with the submitted token.
- `security_headers` returns example defense-in-depth response headers.

The example output encoder is for HTML text, not a universal sanitizer. Use a context-specific control for each output context.

## 4. Review the test cases

Open [`test_secure_patterns.py`](test_secure_patterns.py). It uses a harmless markup string, a SQL-shaped search string, two synthetic owners, and mismatched CSRF tokens. None of these values is sent over a network or executed as code.

A passing test means the reference function meets that test's assertion. It does not prove an entire application is secure.

## 5. Document the outcome

Use the [assessment report](../reports/vulnerability-assessment.md) for scope, observations, and training findings. Use the [remediation plan](../reports/remediation-plan.md) to translate the examples into review steps for a real application.

## Safety boundary

Do not point this exercise at a public website or account. It is designed for local execution with synthetic values only. Any future dynamic assessment needs explicit written authorization and a defined test environment.
