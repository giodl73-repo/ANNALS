# LEXIS Invariants

These entries summarize properties that must remain true for LEXIS fixtures,
source records, graph slices, trace commands, chronicle previews, roles, and
future reuse boundaries.

## LEXIS-I-01: Source Posture Survives Fixture To Graph To Chronicle

**Status:** VERIFIED

**Claim:** Source custody state, source links, rights posture, and
redistribution posture are retained through fixture validation, graph emission,
trace commands, readiness review, and chronicle preview.

**Why it matters:** Source posture is the main guard against unreviewed or
rights-unsafe language evidence becoming a public claim.

**Enforcement:** Source-custody records, fixture source links, validator
diagnostics, graph/trace renderers, readiness review, and artifact manifests
preserve source state.

**Evidence:** `source-custody/README.md`,
`fixtures/planned/golden-scribere-slice/fixture.yaml`,
`docs/specs/source-record-contract.md`, `crates/lexis-cli/src/lib.rs`, and
`README.md`.

## LEXIS-I-02: Candidate Fixtures Fail Closed

**Status:** VERIFIED

**Claim:** Candidate, planned-blocked, unknown, or mismatched source states do
not validate as promoted graph or chronicle evidence.

**Why it matters:** The generated Latin-English batch is valuable review
material, but it must not become accepted corpus evidence by existing on disk.

**Enforcement:** `lexis validate`, `lexis batch validate`,
`lexis source status`, `lexis fixture readiness`, and validator tests block
candidate or blocked source states.

**Evidence:** `README.md`, `reports/candidate-latin-english-100/README.md`,
`reports/candidate-latin-english-100/source-review-priority.md`,
`fixtures/generated/candidate-latin-english-100/`, and
`crates/lexis-cli/src/lib.rs`.

## LEXIS-I-03: Relationship Kinds Preserve Linguistic Meaning

**Status:** VERIFIED

**Claim:** Descent, cognacy, borrowing, calque, sound shift, meaning shift,
script variation, support, dispute, unknown, and rejected alternatives stay
distinct in validation and graph-facing outputs.

**Why it matters:** Collapsing relation kinds converts useful graph structure
into false linguistic authority.

**Enforcement:** Relationship specs, negative fixtures, validator diagnostics,
graph inspection, graph explanation, trace lineage, and unit tests preserve the
claim families.

**Evidence:** `docs/specs/relationship-edges.md`,
`fixtures/planned/negative-borrowing-descent/fixture.yaml`,
`docs/vtrace/VERIFICATION.md`, `crates/lexis-cli/src/lib.rs`, and
`.roles/ROLE.md`.

## LEXIS-I-04: Reconstruction And Attestation Are Not Collapsed

**Status:** VERIFIED

**Claim:** Attested forms, reconstructed roots, inferred stages, unavailable
data, disputed paths, and source-limited claims retain explicit claim posture.

**Why it matters:** A plausible reconstruction or route is useful only when
readers can see that it is not an attested fact.

**Enforcement:** Claim type fields, uncertainty labels, planned PIE and Semitic
fixtures, diagnostic families, and chronicle wording checks preserve posture.

**Evidence:** `docs/vtrace/CODE_RIGOR.md`,
`docs/specs/language-history-model.md`, `docs/specs/validation-diagnostics.md`,
`fixtures/planned/pie-root-mini-slice/fixture.yaml`,
`fixtures/planned/semitic-root-pattern-slice/fixture.yaml`, and
`crates/lexis-cli/src/lib.rs`.

## LEXIS-I-05: Public Chronicle Requires Role Review

**Status:** PARTIAL

**Claim:** Chronicle preview can be generated for bounded review, but public
chronicle or publisher release remains blocked until source, graph, diagnostic,
and role-review evidence all support the release claim.

**Why it matters:** Reviewable prose can read like publication even when the
artifact is intentionally preview-only.

**Enforcement:** Chronicle preview wording, fixture readiness, fixture review,
artifact inventory, Source Custody Reviewer, Graph Semantics Reviewer, and
Chronicle and Assurance Reviewer keep publication separate from preview.

**Evidence:** `README.md`, `docs/specs/chronicle-output.md`,
`fixtures/planned/golden-scribere-slice/fixture.yaml`,
`crates/lexis-cli/src/lib.rs`, and `.roles/ROLE.md`.

## LEXIS-I-06: Historical VTRACE Does Not Override Current State

**Status:** MITIGATED

**Claim:** Settled foundation VTRACE docs remain historical governance evidence,
while current repo status is taken from the current-state bridge, evidence
ledger, README, source custody records, reports, and validation commands.

**Why it matters:** A portfolio summary can otherwise mark implemented CLI,
fixture, graph, source, or chronicle work as absent, or promote historical
planned-only text as current release evidence.

**Enforcement:** `AGENTS.md`, `docs/vtrace/CURRENT_STATE.md`, VTRACE
historical-status notes, PITFALL boundary manifest, and retained policy check
require the implementation-state transition to be visible without rewriting
foundation custody.

**Evidence:** `AGENTS.md`, `README.md`, `docs/vtrace/CURRENT_STATE.md`,
`docs/vtrace/REVIEW.md`, `docs/vtrace/STAGE_EXECUTION.md`,
`docs/vtrace/EVIDENCE.md`, `docs/pitfall-boundaries.v1.json`, and
`tests/check-current-state-boundary.ps1`.
