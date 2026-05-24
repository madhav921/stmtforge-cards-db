# Contributing to StmtForge Cards DB

Thanks for contributing.

## Contribution Principles

- Accuracy over speed
- Reproducibility over ambiguity
- Transparent source attribution
- Backward compatibility whenever practical

## Pull Request Requirements

Every PR that changes rules must include:

- A concise summary of what changed and why
- Source links in each changed card rule
- last_verified update where relevant
- Changelog entry under release notes process
- Passing CI checks

## Rule Authoring Standards

- Keep reward logic deterministic and machine-readable
- Avoid natural-language-only benefits when a structured field is possible
- Preserve schema compatibility unless a migration is announced
- Prefer additive changes over breaking key renames

## Required Review Checklist

- Source URL is official issuer page or clearly documented secondary source
- Earn rates and caps are numerically consistent
- Exclusions are explicitly listed
- Milestone fields follow required keys
- No duplicated card ids

## Branch and Commit Convention

- Branch example: cards/hdfc-millennia-cap-update
- Commit style example: cards: update hdfc_millennia monthly cap

## CI Gates

PRs must pass:

- Schema validation
- Semantic validation
- Duplicate id detection
- Staleness policy checks

## Code of Conduct

By participating, you agree to respectful collaboration and transparent discussion.