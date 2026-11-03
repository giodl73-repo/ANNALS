# DUCHY Principles

## DUCHY-P-01: Source Custody Before History

**Decision rule:** Promote real historical facts only through reviewed source
records, allowed-use posture, confidence labels, and validation commands.

**Rationale:** DUCHY is useful only if source-backed claims are auditable and do
not smuggle restricted text, maps, or commercial-game data into fixtures.

**Test:** A promoted fact cites an accepted source record and passes the
source-backed fact gate.

**Evidence:** `docs/vtrace/source-custody/REVIEW_GATE.md`,
`fixtures/first-real.sources`, `fixtures/first-real.facts`, and
`cargo run --quiet --bin duchy-import -- status fixtures/first-real.sources fixtures/first-real.facts`.

## DUCHY-P-02: Parentage Is Not Every Relationship

**Decision rule:** Use parentage only for materialized containment/title-path
claims; use relation facts for vassalage, confederation membership, composite
crown components, split control, and similar context.

**Rationale:** Flattening every relationship into parentage creates false
hierarchies and hides why rank skips remain valid.

**Test:** Rank-skip explanation runs through relation reports without mutating
parentage counts.

**Evidence:** `REQ-015`, `WP-007`, `parentage-rank-skip-relation-report`, and
`DUCHY-PF-02`.

## DUCHY-P-03: Temporal Forest Before Complete Tree

**Decision rule:** Treat current hierarchy as a measured temporal forest, not a
complete duchy tree.

**Rationale:** The graph can be conflict-free and still have sparse parentage or
rank-skip coverage.

**Test:** Coverage reports name edge fill, weighted span coverage, conflicts,
cycles, rank skips, and gap queues.

**Evidence:** `data/staging/parentage-graph-report.md` and
`docs/vtrace/VERIFICATION.md`.

## DUCHY-P-04: Fixture Canon Beats Rust Literals

**Decision rule:** Source-backed historical IDs, names, spans, parentage, and
relations live in reviewed fixtures, not embedded Rust literals.

**Rationale:** Hardcoded historical facts bypass source review and make later
corrections hard to audit.

**Test:** Source-backed materialization reads `fixtures/first-real.*` and tests
exercise fixture parsing.

**Evidence:** `EVID-022`, `fixtures/first-real.sources`,
`fixtures/first-real.facts`, and `cargo test --quiet`.

## DUCHY-P-05: Game Utility Does Not Authorize Clone Data

**Decision rule:** Keep CK-like design questions at the model/query level and
exclude commercial-game data, mechanics, maps, and balance tables.

**Rationale:** DUCHY supports game design without becoming a clone corpus.

**Test:** Game-facing docs describe use cases while source fixtures cite
independent historical sources.

**Evidence:** `README.md`, `REQ-008`, `.roles/game-systems-reviewer.md`, and
`DUCHY-PF-05`.
