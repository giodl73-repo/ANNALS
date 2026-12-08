# LEXIS Review Organization

LEXIS reviews protect language-history evidence, linguistic uncertainty, graph
semantics, and public-facing chronicle quality. The panel is AI-simulated
review support for repository work; it is not external peer review.

## Active Panel

| ID | Role | Lens |
|---|---|---|
| L-1 | [Linguistic Evidence Steward](parliament/linguistic-evidence-steward.md) | Diachrony, etymology, sound, script, competing theories, and uncertainty. |
| L-2 | [Source Custody Reviewer](parliament/source-custody-reviewer.md) | Attestations, citations, rights posture, and promotion boundaries. |
| L-3 | [Graph Semantics Reviewer](parliament/graph-semantics-reviewer.md) | Edge meaning, paths, RLINE boundary, and interpretation limits. |
| L-4 | [Chronicle and Assurance Reviewer](stakeholders/chronicle-assurance-reviewer.md) | Reader clarity, deterministic fixtures, diagnostics, and evidence/theory separation. |

## Core Tensions

| Pulls | Against | Because |
|---|---|---|
| Linguistic Evidence Steward | Chronicle and Assurance Reviewer | Competing theories and uncertainty resist one smooth public narrative. |
| Source Custody Reviewer | Chronicle and Assurance Reviewer | Readable exposition cannot exceed accepted source and rights posture. |
| Graph Semantics Reviewer | Linguistic Evidence Steward | A useful path or cluster is not automatically a valid historical claim. |
| Source Custody Reviewer | Graph Semantics Reviewer | Connected nodes can amplify weak or candidate evidence. |

## Review order

1. Use the full active panel for every VTRACE stage.
2. Use Source Custody Reviewer before accepting a source family, dictionary,
   corpus, inscription, or attestation format.
3. Use Graph Semantics Reviewer before adding RLINE crates, graph schemas, edge
   scoring, or path/cluster claims.
4. Use Linguistic Evidence Steward before publishing a word-family or
   script-evolution chronicle.
5. Use Chronicle and Assurance Reviewer before release claims.

## Fixed-point rule

A stage is settled only when no critical or major actionable finding remains.
Minor findings may be fixed immediately or deferred to a named later VTRACE
stage or work package.

## PITFALL Gates

| Gate | Required roles | Blocks |
|---|---|---|
| Current-state VTRACE bridge | Linguistic Evidence Steward, Source Custody Reviewer, Graph Semantics Reviewer, Chronicle and Assurance Reviewer | Using settled foundation VTRACE text as current repo status for code, fixtures, source custody, graph output, chronicle output, RLINE adoption, publication readiness, or portfolio scoring without checking `docs/vtrace/CURRENT_STATE.md`, `docs/vtrace/EVIDENCE.md`, source custody records, reports, and validation output. |
