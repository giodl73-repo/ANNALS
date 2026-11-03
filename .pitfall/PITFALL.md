# DUCHY PITFALL Index

DUCHY uses PITFALL to preserve doctrine for historical-title timelines,
source-custodied facts, relation-vs-parentage semantics, and game-design reuse
boundaries.

| Namespace | Kind | Path | Owner |
|---|---|---|---|
| `duchy` | `principles` | [duchy-principles.md](duchy-principles.md) | DUCHY maintainer |
| `duchy` | `invariants` | [duchy-invariants.md](duchy-invariants.md) | DUCHY maintainer |
| `duchy` | `pitfalls` | [duchy-pitfalls.md](duchy-pitfalls.md) | DUCHY maintainer |

## Integration

- ROLES: `.roles/ROLE.md` governs timeline stewardship, territorial lineage,
  source custody, game-system boundaries, and query-interface traceability.
- VTRACE: `docs/vtrace/` and `docs/vtrace/source-custody/` hold the
  mission-to-evidence chain and source review gates that doctrine entries cite.
- Tests: Rust tests and import/report commands are evidence for source,
  materialization, query, and graph invariants.
