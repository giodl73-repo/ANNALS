# ANNALS acceptance record

ANNALS hosts research projects whose source permissions, citations, and
interpretation stay with the owning project. The [project index](projects/README.md)
links the published tools and research records. LUCIA's synthetic comparison
is the representative browser task.

## Verification

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
| --- | --- | --- | --- |
| One useful task | Open the [public LUCIA inspector](https://giodl73-repo.github.io/ANNALS/) at mobile width. Load the synthetic examples and compare with the profile by keyboard. | The native comparison passes and the download matches the displayed result. | Passed in the public sweep. The locked native comparison also returned pass with no findings. |
| One failure and recovery | In a mobile Chromium session, intercept the ordinary example-profile request and respond once with HTTP 200 and an empty body. Load the examples and run the native comparison. | The client retrieves the same fixture through the encoded same-origin path and can complete the comparison. | Passed on the deployed client. The fallback returned the expected 210 bytes and fixture hash. See the [release wave](context/waves/2026-12-08-portfolio-foundation/WAVE.md#live-synthetic-fixture-recovery). |
| Research delivery | Run the custody inspection in the [FONTES acceptance record](projects/acceptance/fontes.md). | The modified textbook classification fails the inspection and the tracked course record passes. | The check flagged the modified edition and recovered both original metadata-only classifications. |

Tested revision: ANNALS `669dfc803eeb60e53f85ac86e5cd242107b0e9b8`. The [public receipt](https://giodl73-repo.github.io/ANNALS/provenance.json) identifies that revision and LUCIA tree `f5ef02d62366628ab0c360568df6a63b278945dd`.

Environment and tool versions: Chromium via Playwright 1.63.0 at 390 by 844 CSS pixels, the locked LUCIA CLI, and Python 3 for the custody inspection.

Reviewer and review date: Automated portfolio verification, 2026-12-13.

Decision and open evidence: The checks cover synthetic comparison and recorded source classifications. Historical source authentication and per-file reuse permissions require separate review under the [integration contract](PROJECT_INTEGRATION.md).
