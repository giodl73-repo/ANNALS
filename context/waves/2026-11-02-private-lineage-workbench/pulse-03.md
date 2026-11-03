# Pulse 03 — adversarial admission and repeatable private core build

All 32 additional native/WASM cases match: fourteen admission refusals, nine
boundary/alias/BOM/metadata reports and nine parser/transport errors. Cases cover
request/document/label/UTF-8 selectors, nodes, edges, combined source categories,
sequence/value/depth limits, identifiers/scalars, caller custody override,
unsupported task/format, malformed/null/multiple YAML documents, missing and
recursive aliases, native ignored metadata and whole-report amplification through
valid YAML aliases. Refusals contain neither partial stdout nor stderr. An
initial sequence fixture counted one fewer item than its label; its construction
was corrected without changing the admission limit or expectation.

The repeatable build verifies 589 original file bodies and 152 frozen CLI
controls, runs all 56 native tests, rechecks the original CLI, builds locked native
and actual WASM, stages Node/web bindings, compares all 184 complete outcomes
and verifies the actual 64 MiB memory maximum. Two original entry docs are mutable;
original lib.rs and change-control history bodies remain preserved. Strict
adapter Clippy and formatting pass. The first orchestrated Node invocation used
the repository cwd instead of the harness directory; the harness now resolves
its own directory, then the complete repeatable build passed. Frozen outputs,
original native algorithms and source decisions are unchanged.

Private core CI pins the reviewed head, verifies event-time/live upload privacy
and uploads diagnostics only. Linux CI evidence remains to be observed. Browser
own-YAML graph/trace task, independent source bytes and output exports, worker
recovery/deadlines/mobile/privacy, full source/notices, outside-Git replay and
actual authenticated demo qualification remain open before merge or snapshot.
Neither a core diagnostic artifact nor this record approves source custody,
candidate graphs, chronicle publication, RLINE reuse or downstream adoption.
