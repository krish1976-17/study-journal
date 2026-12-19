# Remediation plan

This plan separates actions for the repository from controls demonstrated in the training fixture. The repository currently contains no application code, so the fixture controls must be adapted and retested against a real implementation.

## Priority 0: define an assessable application scope

1. Add or identify the application source, dependency manifest, and lockfile.
2. Document the supported runtime, deployment model, data flows, and trust boundaries.
3. Provide a non-production environment with synthetic accounts and data.
4. Record written authorization, test window, in-scope hosts, and prohibited actions before dynamic testing.

**Verification:** A reviewer can build the app from documented steps and identify the exact routes and data stores in scope.

## Priority 1: enforce authorization and safe data handling

| Control | Implementation | Verification |
|---|---|---|
| Per-object access control | Resolve the authenticated user from the server-side session. Check ownership for every read, edit, and delete. Do not rely on hidden UI controls. | Create two test users. Confirm user A cannot read or change user B's note by changing an identifier. |
| Parameterized database access | Use the database driver's parameter-binding API. Keep query structure separate from user input. | Search with quotes and SQL control characters. Confirm results match literal text and do not broaden. |
| Context-specific output encoding | Encode untrusted text at the output sink. Use a template engine's auto-escaping for HTML text and attributes. Avoid placing untrusted values in scripts or styles. | Store a harmless markup marker as a title. Confirm it renders as text in the intended context. |
| CSRF protection | Bind an unpredictable token to the authenticated session. Validate it on every state-changing request. Set appropriate cookie attributes. | Submit a missing and a mismatched token. Confirm the action is rejected without changing data. |

## Priority 2: secure runtime defaults

- Disable debug mode and remove default credentials from non-development environments.
- Set response headers that fit the app, including a tested Content Security Policy, `X-Content-Type-Options`, and `Referrer-Policy`.
- Use HTTPS for deployed traffic. Mark session cookies `Secure`, `HttpOnly`, and an appropriate `SameSite` value.
- Return generic client errors. Keep diagnostic details in access-controlled server logs.
- Review dependencies, pin versions, and update them through a documented process.

**Verification:** Inspect actual production-like responses and deployment configuration. Do not infer runtime security from the sample header function alone.

## Priority 3: regression and release checks

1. Keep authorization, SQL, output-encoding, and CSRF tests in continuous integration.
2. Add dependency and secret scanning to the repository workflow.
3. Log authentication and authorization failures without recording passwords, session tokens, or note contents.
4. Re-run the assessment after significant changes and track each finding to a verified fix.

## Local reference fixture

The functions in [`../lab/secure_patterns.py`](../lab/secure_patterns.py) demonstrate a small subset of these controls. Its unit tests provide regression examples, not production certification.
