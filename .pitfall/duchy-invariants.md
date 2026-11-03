# DUCHY Invariants

## DUCHY-INV-01: Accepted Facts Cite Accepted Sources

**Status:** MITIGATED

**Claim:** Real facts materialize only when their source IDs resolve to accepted
source records with review decisions and confidence labels.

**Why it matters:** Historical claims without source custody are not auditable
and cannot support downstream query answers.

**Enforcement:** `duchy-import status`, source-backed fact validation, and
promotion dry-run/apply gates.

**Evidence:** `REQ-006`, `REQ-014`, `docs/vtrace/source-custody/`, and
`cargo run --quiet --bin duchy-import -- status fixtures/first-real.sources fixtures/first-real.facts`.

## DUCHY-INV-02: Contested Facts Do Not Materialize As Ordinary History

**Status:** MITIGATED

**Claim:** Conflicting source-backed claims are preserved as contested
alternatives and blocked from normal materialization.

**Why it matters:** A single normalized answer can erase uncertainty or
overstate historical agreement.

**Enforcement:** `ContestedFactGroup` tests and query status taxonomy.

**Evidence:** `REQ-012`, `EVID-017`, and `cargo test --quiet`.

## DUCHY-INV-03: Parentage And Relation Facts Stay Separate

**Status:** MITIGATED

**Claim:** Non-parentage relation facts explain context without changing
materialized parentage paths.

**Why it matters:** Relation context can explain rank skips, dependency, or
membership without fabricating an immediate title parent.

**Enforcement:** Relation materializer, title-path trace notes, and rank-skip
relation report.

**Evidence:** `REQ-015`, `WP-007`, `docs/vtrace/VERIFICATION.md`, and
`cargo run --quiet --bin duchy-import -- parentage-rank-skip-relation-report fixtures/first-real.sources fixtures/first-real.facts data/staging/parentage-rank-skip-relation-report.md`.

## DUCHY-INV-04: Hierarchy Reports Must Name Coverage Gaps

**Status:** MITIGATED

**Claim:** Graph reports expose parentage edge fill, weighted span coverage,
rank skips, conflicts, cycles, and unparented titles instead of implying
complete hierarchy.

**Why it matters:** A valid graph can still be sparse enough to mislead
downstream game or query consumers.

**Enforcement:** `parentage-graph-report`, gap queues, and rank-skip reports.

**Evidence:** Current graph report shows 356 titles, 297 parentage edges,
74.29% title-edge fill, 59.73% weighted span coverage, and zero temporal parent
conflicts; `docs/pitfall-boundaries.v1.json`, `docs/vtrace/INTERFACES.md`, and
`tests/check-pitfall-policy.ps1` make those limits part of the promoted claim
surface.

## DUCHY-INV-05: Source-Backed Fixture Data Remains Repo-Owned

**Status:** MITIGATED

**Claim:** Other repos cannot treat DUCHY fixture formats, IDs, or historical
facts as stable APIs without explicit versioning and consumer compatibility
proof.

**Why it matters:** BANISH, QUEST, TIGRIS, and other products may want timeline
data before DUCHY has a reusable contract.

**Enforcement:** README portfolio reuse posture and role review.

**Evidence:** `README.md`, `.roles/ROLE.md`, and `DUCHY-PF-05`.
