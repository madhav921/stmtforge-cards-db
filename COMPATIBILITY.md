# Compatibility Matrix

| Cards DB Schema | Cards DB Version Pattern | Supported StmtForge Core |
|---|---|---|
| card-rule.v1 | 2026.* | >=1.0.0 |

## Notes

- StmtForge core must check schema_version and min_stmtforge_core before activating a snapshot.
- If schema_version is unknown to core, update must be downloaded but not activated.
- Backward compatibility should be preserved for at least two core minor versions when possible.
