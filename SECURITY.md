# Security Policy

## Supported version

Security fixes are provided for the latest release on the default branch.

| Version | Supported |
| --- | --- |
| 1.0.x | Yes |
| Earlier or unreleased versions | No |

## Reporting a vulnerability

Use GitHub's private vulnerability-reporting form:

https://github.com/trongtrd/linear-writing/security/advisories/new

Do not open a public issue for secrets, unsafe command execution, path traversal, permission escalation, private-data exposure, or another exploitable condition. Include the affected version, reproduction steps, impact, and any suggested mitigation. Use synthetic or redacted input whenever possible.

The maintainer will acknowledge a valid report when it is reviewed and will coordinate disclosure after a fix is available. No fixed response-time guarantee is currently offered.

## Security boundary

The current skill package declares no network, subprocess, interactive, or runtime file-write capability. The repository's validation script reads local package files and reports structural findings. The optional `npx skills` installation route invokes a third-party package manager and is outside the runtime permission surface of Linear Writing itself.
