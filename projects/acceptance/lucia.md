# LUCIA membership and acceptance

This host-owned record points to the [project entry point](../lucia/README.md) and
retains the project's own review and verification responsibilities.

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
|---|---|---|---|
| Native fixture | From `projects/lucia`, run `cargo run --locked --quiet -p lucia-history-cli -- compare browser/inspector/web/example-history.json browser/inspector/web/example-profile.json`. | The synthetic profile comparison passes with an empty findings list. | Passed. |
| One useful task | Open the [public inspector](https://giodl73-repo.github.io/ANNALS/) at mobile width. Compare the bundled synthetic examples by keyboard, then replace the event actor with an unknown ID and compare again. | The original comparison passes and its download matches the displayed report. The changed case preserves the passing profile result with an `event_unknown_actor` finding. | Passed. |
| One failure and recovery | With the altered history still present, submit malformed profile JSON. Restore both original inputs and compare again. | Surface `invalid_profile_json`, retain the altered history, and disable stale downloads. The corrected result reproduces the original report. | Passed. The recovered native report matched the original download byte for byte. |
| Source boundary | Inspect the live [example history](https://giodl73-repo.github.io/ANNALS/example-history.json), [source scope](https://giodl73-repo.github.io/ANNALS/SOURCE-SCOPE.md), and [license notices](https://giodl73-repo.github.io/ANNALS/licenses/index.html). | The source reference is a synthetic fixture pointer and delivery describes its software and data scope. | The example points to `synthetic/chapter.md#example`. The source scope includes the buildable software subset and explicitly excludes the chapter and manuscript archive. |

Tested revision: ANNALS `28bef74ccc83bd6882658c8a2236c81efeaf290b`.
The [public build receipt](https://giodl73-repo.github.io/ANNALS/provenance.json)
names LUCIA commit `f813ee7f636ca233fa9ab93846b1b93219c1e627`, whose tree
`dd671a6f9c316e36020d96515430588c45d43777` matches `projects/lucia` in the
verified ANNALS checkout.

Reviewer and review date: Automated portfolio check, 2026-12-13.
Environment and tool versions: Chromium through Playwright 1.63.0 at 390
by 844 CSS pixels, with deployed wasm-bindgen 0.2.127. Reproduce from TRACKER
with `node scripts/check-workbench-ux.cjs <path-to-playwright>`.

Decision and open evidence: The locked native and browser-adapter test
suites passed all seven tests. The fixture demonstrates structural and
profile checks. Historical source authentication and interpretation remain
with the research project.

## Historical citation replay

On base `f70b44bd94a64cd3fece1b023f33e3f09d92dbac`, traced the
[Ptolemaic Egypt overview's Rosetta Stone citation](../lucia/regions/09-egypt-nile/ptolemaic-egypt/SOURCES.md#rosetta-stone-citation-and-reuse)
to British Museum object EA24 and the museum exhibition guide. The guide
supports the 196 BCE date, Ptolemy V context, and three-script decree.
The project record documents the scope of the citation and the museum's
item-specific reuse terms. The native fixture command above returned
`status: pass` and an empty findings list for the synthetic input.
