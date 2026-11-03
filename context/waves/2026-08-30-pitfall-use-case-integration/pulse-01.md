# DUCHY PITFALL Use-Case Integration Pulse 01

Date: 2026-08-30

## Focus

Second-pass PITFALL review for DUCHY, with emphasis on user-mode failures in
historical-title graph claims and portfolio game-design reuse.

## Findings

- `DUCHY-PF-04` tracks the customer-facing failure where a valid graph is
  described as complete historical hierarchy. The current report is useful, but
  it still has 74.29% title-edge fill and 59.73% weighted span coverage.
- `DUCHY-PF-05` tracks the portfolio failure where BANISH, QUEST, TIGRIS, or a
  future game repo copies DUCHY fixtures or identifiers as a stable shared API.
- The existing review panel has enough coverage for this pass: Source Custody
  Reviewer, Territorial Lineage Reviewer, Query Interface Reviewer, and Game
  Systems Reviewer map directly to the open pitfalls.

## Integration

- Added explicit actor, task, surface, mistake, consequence, owner, and test
  fields to the two open pitfalls.
- Added `tests/check-pitfall-policy.ps1` to pin graph-completeness wording,
  reuse boundaries, VTRACE traceability, and role coverage.
- Kept README portfolio reuse posture as the product-facing boundary: DUCHY is
  useful for game-design exploration, but it is not yet a shared dependency.

## Validation

- Passed: `cargo fmt --all -- --check`
- Passed: `cargo test --quiet`
- Passed: `pwsh -NoProfile -File tests/check-pitfall-policy.ps1`
- Passed: PITFALL CLI
- Passed: Python PITFALL checker
- Passed: `git diff --check`
