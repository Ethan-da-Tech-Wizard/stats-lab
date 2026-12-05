# Security Policy

## Supported Versions

Security updates are applied to the latest release and the `main` branch.

| Version | Supported |
| --- | --- |
| `v1.x` / `main` | Yes |
| Older commits | No |

## Reporting a Vulnerability

Please do not open public GitHub issues for suspected security vulnerabilities.

To report a vulnerability privately:

1. Use GitHub's **Private Vulnerability Reporting** feature under the repository's **Security** tab (`Security` -> `Advisories` -> `Report a vulnerability`).
2. Include reproduction steps, affected files or commands, and potential impact.
3. Expect an initial acknowledgment within 7 days and coordinated remediation before public disclosure.

## Credential Hygiene

- Keep `BIGBALLS_API_KEY` in a local, git-ignored `.env` file (see `.env.example`) and never commit real credentials.
- Review `etl.js` before executing against external endpoints or local SQLite databases.
