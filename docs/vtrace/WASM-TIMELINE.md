# Private timeline inspector — DUCHY-local contract v1

The existing native model and custody documents own semantics. This transport
provides a private browser task and does not establish a shared portfolio API.

| ID | Reader task / boundary | Native authority | Evidence |
|---|---|---|---|
| WT-01 | Inspect a title in a signed integer year | `title_path_query_for_title_in_year`, `holder_in_year`, `parentage_for_title_in_year`, `parent_title_in_year`, `relations_for_title_in_year`, `events_for_title` | Full original typed tuple; JSON field-shape checks; browser holder/path task |
| WT-02 | Inspect a seed area without merging area/title identities | `title_path_query_for_area_in_year` | Seed unknown/empty/boundary values; browser area task; native Seed label retained |
| WT-03 | Follow intermediate parentage changes | `transfers_query_for_area_between`, `transfers_for_title_between` | Ordered native transfer records, unsupported area ranks, empty-with-answer versus absent Option; browser two-transfer task |
| WT-04 | Select a title from native active-year or reviewed inventory | `titles_in_year`, `source_backed_titles_from_facts` | Original sorted native records; all 356 reviewed IDs queried at 1900; browser own-year selection |
| WT-05 | Preserve historical provenance and uncertainty | `SourceCatalog::from_metadata_text`, `fact_records_from_text`, original materializers | Exact pinned source/fact hashes; external data assets; subject/path fact fields, source fields and latest stored reviews; no fresh review claim |
| WT-06 | Refuse unauthorized packet mutation and invalid transport | Adapter admission before native query | Native/WASM changed, BOM, CRLF, missing and over-limit cases; browser byte-preservation/UTF-8 tests; raw stdin refusals |
| WT-07 | Avoid stale success after changed or failed questions | Dedicated worker and revision token | Browser cancel, changed controls, late packet reads, worker startup/query/read deadlines, missing-WASM recovery |
| WT-08 | Inspect complete answer and rebuild source | Native JSON projection plus independent full Debug | Every exposed native public field retained; full JSON/Debug downloads; exact source ZIP blobs/modes and outside-Git native/WASM/browser replay |
| WT-09 | Keep graph health separate from completeness | Native readonly `parentage-graph-report` | All coverage, rank-skip, orphan, conflict and cycle metrics shipped together with input/report hashes; original PITFALL policy unchanged |
| WT-10 | Preserve private access and source grants | Existing repository visibility and split/source-specific license records | Workflow event/live-private checks, authenticated artifact download, anonymous 401, original grants and dependency/runtime notices |

Request shape is `{dataset, query}`. Dataset is `seed` or `reviewed`; query is an
explicit tagged operation. Unknown/duplicate fields are refused by Rust. Years
must be native `i32` integers. No JS clamping, lineage calculation or source-class
override. Reviewed operations also require the exact pinned source/fact strings;
SHA-256 admission checks precede native parsing. Packet changes need a separate
native source-custody review and corresponding new versioned evidence.

Native title paths retain status, source class, trace and optional answer. Title
inspection also retains holder, temporal parentage, parent title, relations and
all known title events as separate fields. Title transfers retain native optional
answers, without a synthetic status. Area APIs retain the native Seed-labelled
envelope; the UI offers those only for seed data. The reviewed materializer does
not supply historical areas, holders or events. Missing data is not historical
absence. Events are not silently filtered to a query year, and transfer adjacency
can cross unmodeled gaps while following the starting title identity.

Source evidence includes facts whose subject is the queried title or a returned
path node, in fixture order. Cited source IDs are sorted/deduplicated explicitly
for display, with their original source and latest-review fields. This evidence
is a scoped view, not a complete dossier or renewed review. Native HashMap-based
diagnostic lists, if any, are retained with every message; no diagnostic order
guarantee is made. Ordered answers, paths, transfers, events and traces are never
sorted for comparison or display.

Concrete native-only boundary: source acceptance, conflict resolution, staging,
import, promotion/apply, filesystem review queues and rights decisions. A future
browser workflow for those needs an explicit interaction/storage/rights contract
and independent review/tests. Current delivery imports no new historical facts.

Qualification receipts belong to the child wave, private Actions run and TRACKER
snapshot. This contract is not itself a receipt of delivery, human approval,
complete hierarchy, source authenticity or production readiness.
