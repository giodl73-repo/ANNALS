# Private DUCHY timeline workbench

This document specifies the build and distribution contract. Qualification is
recorded in the private-WASM wave and successful Actions run, rather than inferred
from these instructions.
Use Rust 1.95.0 with wasm32-unknown-unknown, Python 3.12+, Node 22 and
wasm-bindgen CLI exactly 0.2.127. PowerShell is needed for the retained PITFALL
policy check. Source lives at `browser/timeline-workbench` within this repo;
there are no TRACKER-relative build dependencies. Keep the repo root's existing
zero-dependency Cargo crate unchanged. The adapter and oracle have independent
locked workspaces. Set CARGO_TARGET_DIR to an existing shared Cargo cache if
desired; do not clean another session's cache.

From the repository root:

```powershell
python browser/timeline-workbench/build-core.py --bindgen <absolute-path-to-wasm-bindgen>
python browser/timeline-workbench/build-preview.py
```

Serve `target/timeline-preview` with a local static HTTP server and open
`/DUCHY/`. Opening index.html through file:// does not support WASM workers.
The preview is explicitly labelled and does not claim complete source/notices.
The complete package requires a clean committed checkout and passes the
verification and source replay steps below.

The original typed oracle depends only on the retained root crate. Frozen full
Debug values cover all reviewed titles at 1900, representative existence
endpoints, snapshots, seed boundaries/holder/path/transfer semantics, missing
subjects and unsupported area-transfer ranks. Native adapter output is compared
against these original values, and complete structured responses against the
actual compiled WASM. All exposed native public fields, including null fields,
remain in answer JSON; native Debug can be exported independently. Debug is a
diagnostic representation, not a stable public serialization contract.

Requests use explicit native signed 32-bit years. No clamping, date rounding,
historical source fetching, guessed status or client-side lineage calculation.
The Rust transport rejects unknown/duplicate fields, requests over 4096 UTF-8
bytes, IDs over 256 UTF-8 bytes, packet files over 1 MiB and changed packet hashes.
The maximum WASM memory is 64 MiB. The browser has 5-second packet-read,
10-second worker-start and 8-second query deadlines; cancellation or changed
controls terminates stale workers and invalidates old exports. No editable
historical imports are exposed. See SOURCE-SCOPE.md for exact data/license and
native-only custody boundaries.

Title paths return native envelopes with full status/source class/trace/answer.
Holder, temporal parentage, parent record, relations and complete known events
are returned separately. Area paths/transfers retain their native Seed class;
the UI offers them only for seed data. Title transfers retain native Option
semantics, without inventing an envelope. Area transfers resolve a title at the
start year and follow that identity; only Duchy rank is supported by the native
area envelope. Native interval adjacency can cross gaps. No event is silently
filtered to the requested year. The native graph report supplies coverage,
rank-skip, orphan, conflict and cycle metrics together; validity is not coverage.


## Complete source, package and browser verification

From a clean committed checkout after build-core and build-preview:

```powershell
cd browser/timeline-workbench
npm ci
npx playwright test
cd ../..
python browser/timeline-workbench/package-private.py
python browser/timeline-workbench/verify-package.py --git-root .
python browser/timeline-workbench/verify-source.py --bindgen <absolute-path-to-wasm-bindgen>
```

`verify-source.py` extracts source.zip into a temporary directory outside Git,
checks every source blob and mode, builds with the distinct `duchy-replay`
native profile and touched first-party Rust timestamps, replays native/WASM
parity, builds the preview and runs all 21 browser checks. Binary identity across
platforms or source locations is not claimed. Native outputs must still match.
The ZIP retains every tracked source blob and mode, fixed ZIP timestamps and a
`.source-record.json` manifest; no Git history or TRACKER checkout is required.

Final-package browser checks use DUCHY_SITE_DIR=../../target/timeline-release
from the workbench folder. `verify-package.py --site <DUCHY-folder> --base-url
http://127.0.0.1:49304/DUCHY/ --git-root <checkout>` verifies every served file,
source ZIP blob/mode, original guarded body, pinned data byte and notice.

## Private download on another computer

The [private timeline workflow](https://github.com/giodl73-repo/DUCHY/actions/workflows/timeline-workbench.yml)
requires both the event and live repository privacy setting to be private.
There is no Pages deployment. Sign into an authorized GitHub account and select
a successful main run for the desired commit:

```powershell
gh run list --repo giodl73-repo/DUCHY --workflow timeline-workbench.yml --branch main --status success
gh run view <run-id> --repo giodl73-repo/DUCHY --json headSha,conclusion,url
gh run download <run-id> --repo giodl73-repo/DUCHY --name timeline-workbench-private-demo --dir duchy-demo
python -m http.server 49304 --bind 127.0.0.1 --directory duchy-demo
```

Open http://127.0.0.1:49304/DUCHY/. Confirm build.json commit matches the selected
run head SHA. Runtime, complete source.zip, licenses and exact reviewed data
downloads share the authenticated artifact boundary. Artifacts expire after
90 days; rebuild the same source commit to recreate a package. The separate
timeline-workbench-qualification artifact contains machine receipts, native/WASM
controls, source replay results and browser evidence. A green workflow alone is
not a claim that source reviews were renewed or the historical graph is complete.

Detailed task and boundary contract: WT-01..WT-10 in docs/vtrace/WASM-TIMELINE.md within the complete source archive.


`reviewed-data.zip` is independently downloadable and includes exact data,
source-specific rights/attribution records, graph report/input hashes, the
original split LICENSE and custody policies. Its contents are separately scoped
from the MIT runtime. The complete source ZIP remains an exact mixed-scope
repository archive for reproducibility; see SOURCE-SCOPE.md.
