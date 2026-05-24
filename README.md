# StmtForge Cards DB

Public, transparent, versioned credit-card rules database for StmtForge.

This repository contains machine-readable card benefit rules used by the StmtForge optimizer. It is intentionally kept as a source repository that StmtForge clones locally during `stmtforge init`.

## Why This Repository Exists

- Independent git history for card rules and corrections
- Public audit trail for every rules change
- Community contributions with maintainer review
- Offline-first consumption by StmtForge clients after local sync
- Deterministic, explainable optimization inputs

## Scope

This repository stores:

- Card rules (YAML)
- Point valuation tables
- Rule schemas and compatibility metadata
- Release manifests and checksums
- CI validation policies
- Pytest smoke tests and validation scripts

This repository does not store:

- User transaction data
- Credentials, tokens, or private financial records
- Runtime parser logic from StmtForge core

## Repository Layout

- rules/cards/: All card rule YAML files
- schemas/: JSON Schemas for rule validation
- scripts/: Validation and release tooling
- tests/: Smoke tests for manifest/rules integrity
- .github/workflows/: CI pipelines

## Rule Update Lifecycle

1. Contributor opens PR with card rule additions/edits.
2. CI runs schema validation, logical checks, stale-data checks, duplicate checks.
3. Maintainers review source URLs, changelog quality, and semantic correctness.
4. Merge to main triggers release candidate artifacts and checksums.
5. Tagged release publishes immutable snapshot version.
6. StmtForge clients can pull updates with local verification.

## Versioning Model

Rules versioning uses date-based immutable snapshots.

- Stable snapshot example: 2026.05.25
- Beta snapshot example: 2026.05.25-beta.1

Compatibility is declared by a manifest field such as:

- min_stmtforge_core: >=1.0.0
- schema_version: card-rule.v1

## Trust and Integrity

Planned and enforced controls:

- Signed release tags and release artifacts
- SHA-256 checksum manifest per release
- Strict schema and semantic validation in CI
- Mandatory source_url and last_verified for each card
- Public changelog for every release

## Local Consumption in StmtForge

Expected client flow:

1. pip install stmtforge
2. stmtforge init
3. git -C data/cards-db pull
4. stmtforge init

The local clone remains the source of truth; `stmtforge init` copies the active rules snapshot into `data/cards/` for offline use.

## Quality Gates

Every pull request should pass:

- `python scripts/validate_rules.py`
- `pytest -q`

This keeps the repository both machine-validated and contributor-friendly.

## Contribution

Read CONTRIBUTING.md before creating PRs.

Key requirements:

- Include authoritative source URL(s)
- Update last_verified date
- Add clear changelog note
- Keep rules deterministic and explainable

## Security

Please report vulnerabilities according to SECURITY.md.

## License

MIT License.
