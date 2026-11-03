# Pulse 60: PITFALL Doctrine Integration

## Goal

Connect LEXIS's reusable failure memory to the repo's VTRACE, role-review,
fixture, graph, source-custody, and chronicle workflows without rewriting
historical foundation evidence.

## Findings

- `LEXIS-PF-01` is mitigated: graph traces and chronicle previews must retain
  source posture, relationship kind, uncertainty, review state, and preview-only
  labels so they do not become dictionary certainty.
- `LEXIS-PF-02` is mitigated: candidate, blocked, deferred, or placeholder
  source pointers still fail closed for promoted evidence.
- `LEXIS-PF-03` is mitigated: script similarity, transliteration, sound change,
  descent, borrowing, and semantic drift remain separate claim families.
- `LEXIS-PF-04` is mitigated: RLINE or other shared graph tooling may provide
  mechanics only after LEXIS semantics and source labels survive
  consumer-owned checks.
- `LEXIS-PF-05` remains open: older settled VTRACE stage text can still say code
  and fixtures are absent while current README, CLI, source-custody records,
  generated fixtures, graph artifacts, and reports show later implementation
  evidence. Current-state summaries must cite the newer README and pulse table
  rather than rewriting old stage decisions.

## Role Coverage

- Linguistic Evidence Steward protects diachrony, etymology, sound, script,
  competing theories, and uncertainty.
- Source Custody Reviewer blocks source-pointer and rights overclaims.
- Graph Semantics Reviewer prevents path, cluster, and RLINE reuse from becoming
  historical interpretation.
- Chronicle and Assurance Reviewer keeps reader prose, diagnostics, generated
  artifacts, and fixture readiness from becoming release evidence.

## Tracker Integration

LEXIS is a high-value PITFALL adopter for tracker scoring because it combines
source custody, uncertainty, graph semantics, preview prose, and a long VTRACE
history. PITFALL is especially useful here for measuring improvement: before
the doctrine pass, a portfolio status read could over-weight old "future-only"
stage text or overclaim current graph artifacts; after the pass, repo status
has an explicit pointer to the current failure memory and an open PITFALL ID
for current-state drift.

## Validation

- `git diff --check`
- `cargo fmt --check`
- `cargo test`
- `cargo run -p lexis-cli -- validate fixtures/planned/source-pointer-scribere/fixture.yaml`
- `cargo run -p lexis-cli -- validate fixtures/planned/golden-scribere-slice/fixture.yaml`
- `cargo run -p lexis-cli -- graph summary fixtures/planned/golden-scribere-slice/fixture.yaml`
- `cargo run -p lexis-cli -- chronicle preview fixtures/planned/golden-scribere-slice/fixture.yaml`

## Status

complete
