# Security Policy

## Supported Versions

Security fixes apply to the latest stable rules snapshot and currently maintained release branches.

## Reporting a Vulnerability

Please do not open public issues for security vulnerabilities.

Report privately to repository maintainers with:

- Description of issue
- Reproduction steps
- Potential impact
- Suggested mitigation if available

## Supply Chain Protections

This repository is designed for safe data distribution:

- Immutable tagged releases
- Checksum manifest for release artifacts
- Signed tags/releases (recommended and enforced by release process)
- CI validation before merge

## Threat Model Notes

Primary concerns:

- Malicious or manipulated rule changes
- Silent semantic drift in rewards logic
- Poisoned distribution artifacts

Mitigations:

- Branch protection
- Required reviews
- Mandatory CI checks
- Public changelog and reviewable diffs
