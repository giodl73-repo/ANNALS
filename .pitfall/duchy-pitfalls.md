# DUCHY Pitfalls

## DUCHY-PF-01: Source Lead Becomes Historical Fact

**Status:** MITIGATED

**Pattern:** A Wikidata, Wikimedia, Britannica, or search-driver row is treated
as an accepted title fact before source review and fact validation.

**Domain:** Historical-title source ingestion and staging queues.

**Detection difficulty:** Source records, manifests, and candidate rows look
structured, so they can feel more authoritative than their review status allows.

**Structural solution:** Keep metadata-only, reviewed, promoted, rejected, and
blocked states separate; require source-backed fact validation before
materialization.

**Evidence:** `docs/vtrace/source-custody/REVIEW_GATE.md`,
`fixtures/first-real.sources`, `fixtures/first-real.facts`, and
`cargo run --quiet --bin duchy-import -- status fixtures/first-real.sources fixtures/first-real.facts`.

## DUCHY-PF-02: Relation Context Is Flattened Into Parentage

**Status:** MITIGATED

**Pattern:** Vassalage, confederation membership, composite crown components,
federal-state membership, or split control are imported as if they were ordinary
parentage.

**Domain:** Timeline hierarchy, rank-skip explanation, and title-path queries.

**Detection difficulty:** A direct parent edge makes queries simpler and can
look plausible until rank skips, conflicts, or contested spans appear.

**Structural solution:** Use typed relation facts and trace context; leave
parentage unchanged unless the source supports containment/title-path
parentage.

**Evidence:** `REQ-015`, `WP-007`, `parentage-rank-skip-relation-report`, and
`cargo test --quiet`.

## DUCHY-PF-03: Historical Fixture Data Moves Into Rust

**Status:** MITIGATED

**Pattern:** Reviewed historical IDs, names, spans, or parentage facts are
duplicated as Rust literals for convenience.

**Domain:** Source-backed materialization and query examples.

**Detection difficulty:** Tests can pass with hardcoded data while bypassing the
source-custody audit path.

**Structural solution:** Keep source-backed data in fixtures and make Rust read
from those fixtures.

**Evidence:** `EVID-022`, `fixtures/first-real.sources`,
`fixtures/first-real.facts`, and `cargo test --quiet`.

## DUCHY-PF-04: Valid Graph Becomes Complete Hierarchy Claim

**Status:** MITIGATED

**Actor:** Query Interface Reviewer and Game Systems Reviewer.

**Task:** Publish or consume parentage graph health for downstream game-design
or customer-facing summaries.

**Surface:** `data/staging/parentage-graph-report.md`, README capability
summaries, VTRACE verification notes, and downstream scenario docs.

**Pattern:** Zero conflicts and zero cycle years are interpreted as complete
historical hierarchy coverage.

**Likely mistake:** A report or user-facing summary says the hierarchy is
"complete", "solved", or production-ready because conflict and cycle counters
are zero.

**Consequence:** Downstream repos build scenarios on missing parentage,
unexplained rank skips, or sparse early-year coverage while believing the graph
has full historical authority.

**Domain:** Parentage graph reports, downstream game-design use, and customer
or public summaries.

**Detection difficulty:** "timeline: valid" and conflict-free graph metrics
sound stronger than coverage metrics.

**Structural solution:** Every promoted hierarchy claim must carry edge fill,
weighted span coverage, rank-skip, unparented-title, and relation-explanation
metrics.

**Owner:** Query Interface Reviewer owns answer wording; Territorial Lineage
Reviewer owns hierarchy semantics; Game Systems Reviewer owns downstream
scenario use.

**Test:** `pwsh -NoProfile -File tests/check-pitfall-policy.ps1`

**Evidence:** Current graph report shows 356 titles, 297 parentage edges,
74.29% title-edge fill, 59.73% weighted span coverage, zero temporal parent
conflicts, and 551 snapshot years; `docs/pitfall-boundaries.v1.json` blocks
complete-hierarchy claims unless those coverage limits travel with the claim.

## DUCHY-PF-05: Game-Design Reuse Copies Source Corpus As API

**Status:** MITIGATED

**Actor:** Game Systems Reviewer, Query Interface Reviewer, and any downstream
repo trying to reuse DUCHY timelines.

**Task:** Evaluate whether BANISH, QUEST, TIGRIS, or another repo may consume
DUCHY data, identifiers, or fixture formats.

**Surface:** README portfolio reuse posture, `.roles/ROLE.md`,
`docs/vtrace/INTERFACES.md`, fixture paths, and downstream dependency docs.

**Pattern:** BANISH, QUEST, TIGRIS, or another game repo consumes DUCHY facts,
identifiers, or fixture formats as if they were a versioned shared dependency.

**Likely mistake:** A downstream design copies DUCHY IDs, title facts, or TSV
formats because they are convenient and source-backed, then treats that copy as
a stable API.

**Consequence:** Product repos inherit historical-data migration risk, rights
review obligations, and compatibility breakage without a declared contract.

**Domain:** Portfolio reuse, game-design fixtures, and historical-title APIs.

**Detection difficulty:** DUCHY already answers useful questions, so downstream
repos may skip explicit versioning and compatibility proof.

**Structural solution:** Require a downstream manifest, versioned query
contract, source-custody/migration rules, and consumer-owned compatibility tests
before treating DUCHY as a shared dependency.

**Owner:** Game Systems Reviewer owns utility boundaries; Source Custody
Reviewer owns data/citation custody; Query Interface Reviewer owns reusable
contract shape.

**Test:** `pwsh -NoProfile -File tests/check-pitfall-policy.ps1`

**Evidence:** `README.md` portfolio reuse posture, `.roles/ROLE.md`,
`docs/vtrace/INTERFACES.md`, and `docs/pitfall-boundaries.v1.json`.
