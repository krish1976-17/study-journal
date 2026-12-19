# Module 03 learning notes: Web Application Security

**Date:** 2026-12-19  
**Topic:** Secure web application review using an offline training fixture

## Learning objectives

This lab practiced the identify → test → fix → document workflow. It focused on authorization, injection, browser output encoding, CSRF checks, and security headers. The category mapping follows the [OWASP Top 10:2025](https://owasp.org/Top10/2025/).

## What I learned

- **Access control must be enforced for each object.** A user who knows another note's identifier should not receive that note. The server must check ownership on every request.
- **SQL values belong in query parameters.** String concatenation changes query structure. Parameter binding keeps the supplied search text as data.
- **Encoding depends on output context.** HTML escaping is appropriate for a text node. JavaScript, CSS, URL, and attribute contexts need context-specific handling.
- **State-changing requests need CSRF protection.** A server should validate an unpredictable token bound to the user's session and reject missing or mismatched values.
- **Headers reduce common browser risks.** A restrictive Content Security Policy and other response headers provide defense in depth. They do not replace safe output encoding or authorization.
- **Assessment scope matters.** The inspected repository had a README but no application code. The simulated findings in this package are training examples, not verified defects in the repository.

## Tests run

The local fixture tests cover HTML escaping, parameterized SQLite search, note ownership, CSRF token comparison, and example response headers. Run them with:

```bash
python3 -m unittest discover -s lab -v
```

The tests use synthetic data and an in-memory database. They make no network requests and start no server.

## Challenges

The repository did not include an application to test. That limited the real assessment to an inventory review. The lab addresses the learning objectives with isolated examples and keeps their results separate from project findings.

## Next steps

- Add application code and a dependency manifest before conducting an application-level review.
- Define the application owner, test environment, allowed accounts, and test window before any dynamic testing.
- Re-run these controls against the real implementation and record reproducible evidence for each finding.
