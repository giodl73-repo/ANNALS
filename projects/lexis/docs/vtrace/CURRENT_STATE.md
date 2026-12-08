# LEXIS Current-State Bridge

Status: active

Date: 2026-09-02

## Purpose

This note closes the historical-governance/current-implementation gap without
rewriting the settled foundation VTRACE evidence. The foundation review remains
valid as a point-in-time record; this bridge states the current repo status that
must be used for onboarding, portfolio scoring, and future implementation work.

## Current Implementation State

LEXIS now has a Rust workspace and `lexis-cli` implementation scaffold. The CLI
can validate fixtures, list and review source decisions, list fixtures, list and
review slice/scenario/work-package plans, inspect diagnostics, trace word and
lineage neighborhoods, emit or preview graph artifacts, preview chronicles, and
write artifact packages.

The first `scribere` source pointers are accepted for bounded pointer-only
slice use. Candidate Latin-English batch records and other planned source
families remain blocked from graph promotion until source, relationship, and
fixture review accept a bounded slice.

The accepted `scribere` fixture validates and emits graph JSON/DOT. Planned or
candidate fixtures that lack accepted source custody still fail closed or remain
preview-only by design. Chronicle output is a review preview, not publication.

## Historical Foundation Boundary

`docs/vtrace/REVIEW.md`, `docs/vtrace/STAGE_EXECUTION.md`, and other settled
foundation-stage docs contain historical statements such as "no code",
"fixtures blocked", or "graph output absent". Those statements describe the
foundation wave. They are not current repo status after the implementation
scaffold and `scribere` slice work.

Do not delete those historical statements. Current summaries must cite this
bridge, `README.md`, `docs/vtrace/EVIDENCE.md`, `source-custody/README.md`, and
the relevant validation commands instead.

## Promotion Boundary

Current implementation evidence does not make LEXIS release-ready. Public
chronicles, publisher handoff, reusable graph contracts, RLINE adoption, and
general dictionary or etymology claims remain blocked until source custody,
relationship semantics, fixture readiness, graph preservation, chronicle
wording, and role review all pass for the named release artifact.

## Evidence

- `README.md`
- `docs/vtrace/EVIDENCE.md`
- `docs/vtrace/REVIEW.md`
- `docs/vtrace/STAGE_EXECUTION.md`
- `source-custody/README.md`
- `reports/candidate-latin-english-100/README.md`
- `crates/lexis-cli/src/lib.rs`
- `tests/check-current-state-boundary.ps1`
