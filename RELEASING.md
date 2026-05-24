# Releasing StmtForge Cards DB

## Pre-release checklist

- All CI checks passing
- rules/_manifest.yaml updated
- CHANGELOG.md updated
- Compatibility fields reviewed

## Release steps

1. Regenerate checksum manifest for rules files.
2. Update version in rules/_manifest.yaml.
3. Commit release prep changes.
4. Create signed git tag with release version.
5. Publish GitHub Release with notes and checksum artifact.

## Post-release verification

- Verify release tag and notes
- Verify checksum artifact availability
- Test client pull from a clean StmtForge install
