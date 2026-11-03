# LEXIS Principles

These entries summarize durable LEXIS decision rules for language-history
evidence, source custody, graph semantics, uncertainty, and chronicle output.

## LEXIS-P-01: Language History Is Evidence Graph, Not Dictionary

**Status:** ACTIVE

**Statement:** LEXIS traces word, sound, script, meaning, source, theory, and
lineage relationships as evidence-bearing graph claims; it is not a general
dictionary, translation app, or language-learning surface.

**Rationale:** A dictionary-style summary can hide claim posture, source limits,
relationship alternatives, and the distinction between attestation and theory.

**Decision rule:** Promoted output must preserve bounded scope, source links,
relationship kinds, uncertainty labels, and review state instead of flattening
claims into a single definition or etymology note.

**Evidence:** `README.md`, `DOMAIN_BACKLOG.md`, `docs/vtrace/REQUIREMENTS.md`,
`docs/specs/language-history-model.md`, and `.roles/ROLE.md`.

## LEXIS-P-02: Source Custody Precedes Promotion

**Status:** ACTIVE

**Statement:** Source pointers, rights posture, redistribution posture, and
source-review state must be recorded before a fixture, graph, chronicle, or
publisher artifact can promote a language-history claim.

**Rationale:** Linguistic evidence can look precise while depending on
candidate, restricted, copied, or unreviewed source material.

**Decision rule:** Any source state other than `accepted_for_slice` holds graph
and chronicle promotion unless the artifact is explicitly a negative or
candidate-review input.

**Evidence:** `source-custody/README.md`, `docs/specs/source-custody.md`,
`docs/specs/source-record-contract.md`, `crates/lexis-cli/src/lib.rs`, and
`reports/candidate-latin-english-100/README.md`.

## LEXIS-P-03: Uncertainty And Theory Stay Visible

**Status:** ACTIVE

**Statement:** Reconstruction, inference, disputed theory, unknown paths,
source-limited claims, and rejected alternatives remain visible through
validation, graph output, trace commands, and chronicle preview.

**Rationale:** Language-history work is vulnerable to overclaiming when a
plausible path is rendered as proof.

**Decision rule:** Missing evidence, reconstruction, dispute, unavailable data,
and alternatives must remain labelled and reviewable; they cannot be promoted
as certainty.

**Evidence:** `docs/vtrace/CODE_RIGOR.md`, `docs/vtrace/VERIFICATION.md`,
`docs/specs/validation-diagnostics.md`, `docs/specs/chronicle-output.md`, and
`crates/lexis-cli/src/lib.rs`.

## LEXIS-P-04: Script, Sound, Meaning, And Lineage Stay Separate

**Status:** ACTIVE

**Statement:** Script similarity, sound change, semantic drift, descent,
cognacy, borrowing, calque, support, and dispute are separate claim families
and cannot substitute for each other.

**Rationale:** A useful graph path or similar-looking form is not automatically
a valid etymological, phonological, or historical claim.

**Decision rule:** Relationship kinds and claim types must preserve their
linguistic meaning in fixtures, graph output, trace output, and chronicle
preview.

**Evidence:** `docs/specs/relationship-edges.md`,
`docs/specs/graph-slice.md`, `LANGUAGE_SLICE_PACKAGES.md`,
`fixtures/planned/negative-borrowing-descent/fixture.yaml`, and
`crates/lexis-cli/src/lib.rs`.

## LEXIS-P-05: Specialist Semantics Stay Local

**Status:** ACTIVE

**Statement:** LEXIS owns linguistic interpretation, source policy, scoring,
fixture vocabulary, diagnostic vocabulary, and chronicle wording; RLINE or
other repos may only provide mechanics after preservation is proven.

**Rationale:** Reusable graph tooling can accidentally absorb domain semantics
or drop labels that make language-history claims reviewable.

**Decision rule:** External graph or publisher handoff remains blocked until a
versioned contract and consumer-owned compatibility checks preserve LEXIS edge
kinds, claim types, uncertainty, source links, and review state.

**Evidence:** `README.md`, `docs/vtrace/PACKAGE_BOUNDARIES.md`,
`docs/vtrace/CONTRACT_BOUNDARIES.md`, `docs/vtrace/CODE_RIGOR.md`, and
`.roles/ROLE.md`.
