# Pulse 02 — Rust/WASM query contract

Status: complete core qualification; browser/package/delivery pending pulse 03.

The independent original oracle has 584 full typed answers. Native adapter and
actual 64 MiB-bounded WASM agree on 611 full responses; three raw stdin refusals
also pass. All 79 original native tests and PITFALL policy checks pass. Adapter
clippy with warnings denied and root/oracle/adapter formatting checks pass.
Original root source, tests, accepted/staging data, role/policy docs and grants
remain guarded. No historical source/fact text is embedded in the WASM binary.

The 27 additional cases exercise exact/over-size, UTF-8 byte limits, malformed,
unknown/duplicate fields and enum variants, signed integer years, changed/BOM/
CRLF/missing historical packets, seed packet rejection and the native reviewed
area API's Seed-labelled unknown envelope. JSON retains every exposed native
public field. Events, traces, paths and transfers retain their full native order.
The original Debug channel is exported independently. Source evidence retains
all subject/path facts and exact source/latest-review fields, with records
ordered explicitly by source ID. No confidence or review decision is invented.

Transport profile v1 is local to DUCHY; it is not a stable portfolio API. See
BUILD.md for byte limits, source hashes, operation semantics and native-only
custody triggers. Validation: `python browser/timeline-workbench/build-core.py
--bindgen <absolute-wasm-bindgen-0.2.127-path>`.
