# LEXIS VTRACE Package

This directory is the LEXIS VTRACE control package. It records why LEXIS exists,
what behavior is controlled, what remains blocked, which roles review claims,
and what evidence supports the current foundation-readiness claim.

## Source Of Truth Map

| Question | File |
|---|---|
| Why does LEXIS exist? | `MISSION.md` |
| How is LEXIS used? | `CONOPS.md` |
| How should LEXIS communicate claims? | `COMMUNICATIONS_STRATEGY.md` |
| What must LEXIS provide? | `REQUIREMENTS.md` |
| What controlled vocabulary exists? | `SPECIFICATION_BASELINE.md` |
| How is the language-history world mapped? | `PROBLEM_SPACE_MAP.md` |
| Where do domain discoveries wait before becoming specs or packages? | `../../DOMAIN_BACKLOG.md` |
| How does research become requirements input? | `RESEARCH_PLAN.md`, `../../RESEARCH_PLAN.md` |
| What shape must future specs follow? | `SPEC_MODEL.md` |
| How is the repo organized? | `ARCHITECTURE.md`, `PACKAGE_BOUNDARIES.md` |
| Which future interfaces are planned? | `INTERFACES.md`, `CONTRACT_BOUNDARIES.md` |
| Which designs govern views and chronicles? | `DESIGN.md`, `SCENARIO_MODEL.md` |
| Which diagnostics and fixtures are planned? | `DIAGNOSTIC_MODEL.md`, `FIXTURE_MODEL.md` |
| What rigor applies before code? | `CODE_RIGOR.md` |
| What changes are requested? | `CHANGE_CONTROL.md` |
| Which packages are planned? | `IMPLEMENTATION_PLAN.md`, `WORK_PACKAGES.md` |
| What proves the current state? | `VERIFICATION.md`, `VALIDATION.md`, `TRACE.md`, `EVIDENCE.md` |
| What source basis applies? | `SOURCE_BASIS.md` |
| Which roles govern review? | `ROLE_RECOMMENDATIONS.md`, `REVIEW_CHECKLISTS.md`, `REVIEW.md` |
| Which stage is LEXIS in? | `STAGE_EXECUTION.md` |

## Current Claim

LEXIS is VTRACE-ready as a historical docs-first foundation and now has a
bounded Rust implementation scaffold. Current implementation status is recorded
in `CURRENT_STATE.md`; do not use this foundation package alone to claim code,
fixture, source-custody, graph, chronicle, or release status.
