# LEXIS membership and acceptance

This host-owned record points to the [project entry point](../lexis/README.md) and
retains the project's own review and verification responsibilities.

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
|---|---|---|---|
| One useful task | Run the README's scribere slice generation and generated-fixture batch validation. | The generated fixture is available and the batch validates. | Passed. The generated scribere fixture validated with three forms and seven relationships. Batch validation reported one valid fixture and 115 invalid candidates. |
| One failure and recovery | Try validation with an absent fixture directory, then rerun with fixtures/generated. | The corrected validation addresses the retained fixture set. | Passed. The absent directory returned an error. Retrying against the retained directory reproduced the same batch report. |

Tested revision: ANNALS `cca249e0b0b9292286f423f98da6c21ae73ffd4b`, project tree `b85f10cb90cea1f866cbb04a9cf7147db0a9892e`.
Reviewer and review date: Automated portfolio replay, 2026-12-15 on Windows.
Decision and open evidence: The scribere fixture was generated under the ignored target directory inside the LEXIS root. The invalid candidates remain subject to the [source custody boundary](../lexis/docs/vtrace/CURRENT_STATE.md).
