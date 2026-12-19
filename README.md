# Study Journal — Module 03: Web Application Security

This repository contains a safe, offline Web Application Security lab for the Module 03 learning objectives. It combines study notes, an OWASP Top 10:2025 review, a clearly labeled training assessment, remediation guidance, and a small Python test fixture.

## Assessment scope

The repository initially contained only this journal README. It had no application source, dependencies, routes, or runtime to assess. The report therefore separates observations about the repository from simulated training findings. No production target was scanned or tested.

The training fixture uses synthetic data and an in-memory SQLite database. It does not start a server, connect to a network, or require credentials. Example attack strings are treated as inert test input.

## Lab deliverables

- [Module 03 learning notes](notes/module-03-learning-notes.md)
- [OWASP Top 10:2025 analysis](reports/owasp-top-10-analysis.md)
- [Vulnerability assessment report](reports/vulnerability-assessment.md)
- [Remediation plan](reports/remediation-plan.md)
- [Offline demo walkthrough](lab/demo-walkthrough.md)
- [LinkedIn post draft](LINKEDIN_POST_DRAFT.md)

## Run the local checks

Use Python 3.10 or newer. From the repository root, run:

```bash
python3 -m unittest discover -s lab -v
```

The tests exercise HTML text escaping, parameterized SQLite queries, per-user note ownership, CSRF token comparison, and example response headers. They use only the Python standard library.

## Identify → Test → Fix → Document

1. **Identify:** inventory repository files and define the authorized scope.
2. **Test:** run the local tests against the secure reference patterns.
3. **Fix:** compare each simulated unsafe pattern with the defensive implementation.
4. **Document:** use the notes, assessment, and remediation plan to record results and limitations.

## Journal entry template

- Date:
- Topic:
- Key takeaways:
- Challenges:
- Next steps:
