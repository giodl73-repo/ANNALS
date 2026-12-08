# LEXIS Pitfalls

These entries capture recurring language-history evidence failure classes and
map them to LEXIS controls or open repo-local risks.

## LEXIS-PF-01: Etymology Graph Becomes Dictionary Certainty

**Status:** MITIGATED

**Pattern:** A bounded graph, trace output, or chronicle preview is read as a
complete dictionary entry, certain etymology, or language-learning definition.

**Domain:** Graph output, trace commands, chronicle preview, README claims,
fixture review, public demos, and publisher handoff.

**Detection difficulty:** Graph paths and prose summaries are readable, so
reviewers may miss source limits, candidate states, and alternatives unless
the labels remain visible.

**Structural solution:** Keep source posture, uncertainty, relationship kind,
review state, preview-only wording, and non-goals visible in every promoted
surface.

**Evidence:** `README.md`, `docs/specs/chronicle-output.md`,
`docs/vtrace/CODE_RIGOR.md`, and `crates/lexis-cli/src/lib.rs`.

## LEXIS-PF-02: Candidate Source Pointer Becomes Accepted Evidence

**Status:** MITIGATED

**Pattern:** Candidate, blocked, deferred, or placeholder source pointers are
used to validate fixtures, emit graph evidence, publish chronicles, or support
publisher artifacts.

**Domain:** Source custody, planned fixtures, generated Latin-English batch,
batch reports, validator diagnostics, graph emission, and readiness review.

**Detection difficulty:** Candidate fixtures and source-review records are
substantial artifacts, and their existence can look like acceptance.

**Structural solution:** Require `accepted_for_slice` source custody before
claim support, block candidate states in validation, and keep candidate batches
invalid by design until source/relationship review promotes individual slices.

**Evidence:** `source-custody/README.md`,
`reports/candidate-latin-english-100/README.md`,
`reports/candidate-latin-english-100/source-review-priority.md`, and
`crates/lexis-cli/src/lib.rs`.

## LEXIS-PF-03: Script Similarity Masquerades As Sound Or Lineage

**Status:** MITIGATED

**Pattern:** Visual form, transliteration, script lane, or alphabet similarity
is treated as sound change, descent, cognacy, borrowing, or proof of relation.

**Domain:** Script-alphabet slice, glyph/graph/write meta-slice, relationship
edges, graph path, graph explain, and chronicle preview.

**Detection difficulty:** Similar-looking forms and letters are easy to explain
to readers, while script, sound, morphology, and etymology need separate
specialist review.

**Structural solution:** Preserve `script_variant_of` as a distinct edge kind,
require source posture for relation claims, include negative/dispute examples,
and block graph promotion for planned script/meta slices until source custody
is accepted.

**Evidence:** `docs/specs/relationship-edges.md`,
`fixtures/planned/script-alphabet-slice/fixture.yaml`,
`fixtures/planned/glyph-graph-write-meta-slice/fixture.yaml`, and
`.roles/ROLE.md`.

## LEXIS-PF-04: RLINE Or Other Reuse Absorbs Linguistic Semantics

**Status:** MITIGATED

**Pattern:** Shared graph mechanics, publisher layers, or downstream repos
treat LEXIS fixture schemas, relationship kinds, diagnostic vocabulary,
uncertainty labels, or source policy as reusable generic contracts.

**Domain:** RLINE planning, graph slice output, dependency adoption,
package/contract boundaries, generated artifacts, and portfolio reuse.

**Detection difficulty:** Reuse pressure grows when graph commands and
artifacts work, even though the linguistic semantics are domain-specific.

**Structural solution:** Keep RLINE as mechanics only, require preservation
checks before external graph adoption, and block downstream contracts until a
versioned interface plus consumer compatibility tests exist.

**Evidence:** `README.md`, `docs/vtrace/PACKAGE_BOUNDARIES.md`,
`docs/vtrace/CONTRACT_BOUNDARIES.md`, and `docs/vtrace/CODE_RIGOR.md`.

## LEXIS-PF-05: Historical Governance Text Lags Current Implementation

**Status:** MITIGATED

**Pattern:** Settled foundation VTRACE docs still describe code, fixtures,
source-custody decisions, graph output, and chronicle output as absent or
future-only after the repo has added Rust CLI commands, accepted `scribere`
source pointers, generated fixtures, graph artifacts, and preview chronicles.

**Domain:** VTRACE review docs, README validation, source custody, fixture
promotion, reports, customer-facing readiness, research packet, and portfolio
status scoring.

**Detection difficulty:** The newer README, source-custody records, code, and
reports are accurate, while historical VTRACE stage docs remain internally
settled and can be mistaken for current repo status.

**Structural solution:** Add a follow-up VTRACE pulse that records the
implementation-state transition without rewriting historical evidence, updates
current-state status fields, and links validation output to the accepted
`scribere` and candidate-batch boundaries.

**Evidence:** `README.md`, `docs/vtrace/REVIEW.md`,
`docs/vtrace/STAGE_EXECUTION.md`, `docs/specs/fixture-promotion.md`,
`docs/vtrace/CURRENT_STATE.md`, `docs/vtrace/EVIDENCE.md`,
`source-custody/README.md`, `reports/candidate-latin-english-100/README.md`,
`docs/pitfall-boundaries.v1.json`, and
`tests/check-current-state-boundary.ps1`.
