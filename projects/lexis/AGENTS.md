# LEXIS Agent Instructions

Read `README.md`, `PRODUCT_PLAN.md`, and `docs/vtrace/CURRENT_STATE.md` before
changing this repo. `docs/vtrace/CURRENT_STATE.md` is the current-status bridge
between the settled foundation VTRACE package and the later Rust implementation
slice.

Preserve the historical foundation VTRACE record. Older settled stage docs may
describe code, fixtures, source-custody decisions, graph output, or chronicle
output as future-only because they recorded the foundation wave at that time.
Do not rewrite that historical custody to make it look current.

For current work, use the active implementation evidence:

- accepted pointer-only `scribere` source decisions in `source-custody/`;
- generated and planned fixtures under `fixtures/`;
- Rust CLI validation, trace, source, slice, scenario, graph, chronicle, and
  artifact commands in `crates/lexis-cli`;
- preview graph and chronicle artifacts under `artifacts/`;
- current validation commands in `README.md`.

Candidate source batches, preview graphs, and chronicle previews remain
non-publication evidence. Do not promote candidate fixtures, source-limited
graphs, preview chronicles, or RLINE-facing structures without source custody,
relationship review, fixture readiness, and role review.
