# OWASP Top 10:2025 analysis

The OWASP Top 10:2025 is the current awareness list used for this lab. The categories below are review prompts for a hypothetical study-journal application. They are not findings about this repository, which contains no application code.

| Category | Study-journal review prompt | Evidence available in this repository |
|---|---|---|
| [A01:2025 Broken Access Control](https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/) | Verify that users can read, edit, and delete only their own journal entries. Check authorization on every object and action. | No routes or application logic to review. Ownership is demonstrated in the local fixture. |
| [A02:2025 Security Misconfiguration](https://owasp.org/Top10/2025/A02_2025-Security_Misconfiguration/) | Review debug settings, default credentials, CORS, cookie attributes, error pages, and browser security headers. | No runtime configuration or HTTP responses are present. The fixture shows example response headers. |
| [A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/2025/A03_2025-Software_Supply_Chain_Failures/) | Inventory direct and transitive dependencies, pin versions, review provenance, and scan build workflows. | No dependency manifest, lockfile, or build workflow is present. |
| [A04:2025 Cryptographic Failures](https://owasp.org/Top10/2025/A04_2025-Cryptographic_Failures/) | Protect sessions and sensitive notes in transit and at rest. Avoid custom cryptography and exposed secrets. | No storage, transport, session, or secret-management implementation is present. |
| [A05:2025 Injection](https://owasp.org/Top10/2025/A05_2025-Injection/) | Use parameterized database queries and context-aware output encoding. Review all untrusted input flowing into interpreters or HTML. | No application input sinks are present. The fixture tests parameter binding and HTML text escaping. |
| [A06:2025 Insecure Design](https://owasp.org/Top10/2025/A06_2025-Insecure_Design/) | Define privacy boundaries, sharing rules, abuse cases, and safe defaults before implementation. | No architecture or product requirements are present. |
| [A07:2025 Authentication Failures](https://owasp.org/Top10/2025/A07_2025-Authentication_Failures/) | Review password handling, session lifetime, recovery, rate limits, and account protections. | No authentication code is present. |
| [A08:2025 Software or Data Integrity Failures](https://owasp.org/Top10/2025/A08_2025-Software_or_Data_Integrity_Failures/) | Validate trusted update paths and serialized data. Protect build and release processes from unauthorized changes. | No update, serialization, or release pipeline is present. |
| [A09:2025 Security Logging and Alerting Failures](https://owasp.org/Top10/2025/A09_2025-Security_Logging_and_Alerting_Failures/) | Log relevant access-control and authentication events. Protect logs and avoid storing passwords, tokens, or private note contents. | No application logging or alerting code is present. |
| [A10:2025 Mishandling of Exceptional Conditions](https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/) | Fail safely on database, validation, and authorization errors. Return generic client errors while retaining useful server-side diagnostics. | No error-handling or runtime paths are present. |

## Lab focus

The offline fixture provides testable examples for A01 and A05. It also demonstrates token comparison for CSRF defense and example headers relevant to A02. These examples are educational controls; they do not establish that a deployed system is secure.

## Source

- OWASP, [Top 10:2025](https://owasp.org/Top10/2025/), accessed 2026-12-19.
