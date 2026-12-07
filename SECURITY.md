# Security and privacy reports

Do not put credentials, student records, unpublished research, exploit details, or private institutional documents in a public issue. Use [GitHub private vulnerability reporting](https://github.com/ai-campus-index/campus-commons/security/advisories/new) to contact repository maintainers. Private reporting is enabled for this repository.

If GitHub private reporting is unavailable, contact an already-known maintainer privately before sharing sensitive details. No response-time service is promised.

Include the affected revision, a synthetic reproducer, expected and actual behavior, and impact. Prompt injection, unauthorized data disclosure, cross-institution mixing, and misleading consequential advice are in scope. Do not test against live campus systems without their explicit authorization.

The standard-library tools here do not make network calls. Future connectors require a separate review of credentials, scopes, tenant isolation, audit, retention, error handling, and rollback. Repository validation is not a security certification or a complete secret/PII scanner.
