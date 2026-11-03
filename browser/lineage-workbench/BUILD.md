# Private LEXIS review core checkpoint

This is not a finished browser or qualified private demo. See the child wave
for remaining admission, UI, source/notices/replay and private-delivery gates.
Use Rust 1.95.0, wasm32-unknown-unknown, Python 3.11+, Node.js 22+ and
wasm-bindgen-cli exactly 0.2.127. CARGO_TARGET_DIR may point to a reusable cache.
Native code and its 17 shared dependency versions remain owned by this repo.

```sh
cargo +1.95.0 fmt --all --check
cargo +1.95.0 test --workspace --locked
cargo +1.95.0 build --manifest-path browser/lineage-workbench/Cargo.toml --release --locked
python browser/lineage-workbench/qualify-core.py
```

Set CARGO_TARGET_WASM32_UNKNOWN_UNKNOWN_RUSTFLAGS to
`-C link-arg=--max-memory=67108864` before compiling the actual module:

```sh
cargo +1.95.0 build --manifest-path browser/lineage-workbench/Cargo.toml --lib --release --target wasm32-unknown-unknown --locked
wasm-bindgen TARGET/wasm32-unknown-unknown/release/lexis_lineage_workbench.wasm --target nodejs --out-dir browser/lineage-workbench/.cache/node
cd browser/lineage-workbench
node qualify-wasm.cjs
```

Replace TARGET with CARGO_TARGET_DIR (or the actual Cargo target). Native/WASM
qualification compares every complete adapter response, independently retaining
all 152 frozen original CLI stdout/stderr/exit outcomes across eight fixtures.
The adapter embeds 109 repository custody records; caller custody is not accepted
in requests. Stored acceptance is a supplied repository review state, not source
authentication or historical truth. Missing/malformed/duplicate custody tests
remain native. Preview/blocked emission, direction, uncertainty and diagnostics
retain original behavior. JSON request fields are document, fixture_label,
operation and optional first/second/format selectors. Unknown transport fields
are rejected. Unknown YAML fields keep native ignored semantics; source text
must remain independently preserved by the future UI.

The actual module memory maximum is verified as 64 MiB. Request/document/report
limits are 1 MiB/256 KiB/2 MiB. Typed admission counts and all remaining adversarial
tests are recorded in pulse-02. No partial output is returned on whole-report
refusal. Original YAML parsing and existing validation/rendering remain in Rust;
JavaScript does not reimplement linguistic or graph rules.

Repository/source/content/artifacts stay private. No public Pages, source subset,
visibility change, source acceptance, chronicle publication or RLINE adoption is
authorized. Owner giodl73-repo; review on public-subset, visibility, private-fixture
or delivery-contract changes. Preserve original MIT software/technical docs and
CC BY-NC 4.0 content, prior grants and third-party terms. Full exact source and
notices, outside-Git replay and authenticated final-package tests remain required.


## Repeatable core qualification

```sh
python browser/lineage-workbench/build-core.py --bindgen /path/to/wasm-bindgen
```

This checks original file bodies and frozen controls, runs all 56 native tests,
rechecks the original CLI, builds native and actual WASM, stages Node/web bindings,
compares 152 full task responses plus 32 admission/parser/transport outcomes and
verifies the actual 64 MiB module memory maximum. Fourteen refusals contain no
partial stdout/stderr; nine successful boundary/alias/metadata reports and nine
errors retain complete native/WASM parity. The initial sequence-count fixture
was corrected to use the actual number of sequence items; limits are unchanged.

Private core CI pins the reviewed source head, checks event-time and live upload
privacy and uploads diagnostics only. Its output is not a finished browser or
source/notices-qualified delivery. Outside-Git replay and final private demo
qualification remain later gates.


The expanded corpus now contains 35 admission/parser/transport outcomes (fourteen
refusals, nine reports and twelve errors), for 187 complete native/WASM responses.
Recursive value aliases, native parser depth and alias repetition failures also
match original CLI stderr/exit2 independently. The earlier 32-case checkpoint is
retained as historical evidence in pulse-03.


## Development browser task

```sh
python browser/lineage-workbench/build-preview.py --bindgen /path/to/wasm-bindgen
cd browser/lineage-workbench
npm ci --ignore-scripts
npx playwright install chromium
npm run test:browser
cd ../..
python -m http.server 8787 --directory target/lineage-prototype --bind 127.0.0.1
```

Open http://127.0.0.1:8787/LEXIS/. The private development preview exposes all
15 native review operations, exact stdout/stderr/report exports, independent
original/current/rejected source bytes and native JSON graph tables. Tables show
stored direction, kind, claim/uncertainty, review and source posture; selecting
an ID prepares tracing/explanation without interpreting history. Candidate
preview and blocked validated emission remain distinct. Developer source ZIP
is marked dirty when applicable and has not passed final exact source/mode/
notices/replay/authenticated-delivery qualification. Keep it private.


## Final private package and source replay

Commit all changes and build a fresh clean preview. Then run:

```sh
python browser/lineage-workbench/package-private.py
python browser/lineage-workbench/verify-package.py
python browser/lineage-workbench/verify-source.py --bindgen /path/to/wasm-bindgen
```

Final target/lineage-release/LEXIS includes every raw committed blob/mode,
fixed ZIP timestamps, original split LICENSE, dependency/runtime notices and
inventory. Delivered source extracts to system temporary storage outside Git,
hashes every file and recompiles first-party Rust under lexis-replay. It must
pass 56 native tests, 152 original CLI/full native-WASM reports, 35 admission cases
and 17 browser tests. No cached checkout test binary stands in for source.

Only a full successful private workflow uploads lineage-workbench-private-demo.
Download with LEXIS access, verify inventory, then serve only on loopback:

```sh
gh run download RUN_ID --repo giodl73-repo/LEXIS --name lineage-workbench-private-demo --dir /path/to/private-lexis
python browser/lineage-workbench/verify-package.py --site /path/to/private-lexis/LEXIS
python -m http.server 8787 --directory /path/to/private-lexis --bind 127.0.0.1
```

Open http://127.0.0.1:8787/LEXIS/. Compare every served byte using verify-package.py
with downloaded --site and --base-url http://127.0.0.1:8787/LEXIS/.
See SOURCE-SCOPE.md. Implementation is not qualification; expired artifacts need
rebuild and requalification. Source/custody/graph/chronicle publication remains
private and separate from developer demo delivery.


The frozen original-cli-controls.json has a file-specific Git eol=lf attribute.
Its strict byte hash must match even when Windows autocrlf is enabled; do not
rewrite controls or relax the guard to accommodate outer JSON checkout endings.
