# FONTES membership and acceptance

This host-owned record points to the [project entry point](../fontes/README.md) and
retains the project's own review and verification responsibilities.

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
|---|---|---|---|
| One useful task | Inspect the [MIT 18.06 source record](../fontes/sources/mit/ocw/18-06-linear-algebra/work.json). | Identify the course, canonical URL, license field, and child-source fetch policies. | Verified the record identifies the Spring 2010 course, labels its course content CC BY-NC-SA 4.0, and records per-source exceptions. |
| One failure and recovery | Run the custody inspection below with a copied record that temporarily sets the fourth-edition textbook policy to `bundle_allowed`, then check the original record. | Flag the changed edition and recover both `metadata_only` textbook classifications from the tracked record. | The inspection rejected `fontes:mit:ocw:18-06:strang-introduction-to-linear-algebra-4e` and accepted both unchanged editions. |
| Boundary check | Compare the course download entry with the assigned Strang textbook records. | The course bundle carries conditions, while the textbook remains metadata-only. | The record marks the download `bundle_allowed` subject to attribution and per-file checks, and both textbook entries `metadata_only`. |

Tested revision: ANNALS `669dfc803eeb60e53f85ac86e5cd242107b0e9b8`.
Reviewer and review date: Automated portfolio inspection, 2026-12-13.
Decision and open evidence: Verified the repository's recorded custody
classifications. Actual fetching and per-file permission review remain
separate steps under the recorded policy.

## Repeat the custody inspection

Run this PowerShell block from the ANNALS root. It changes a copy in memory
and exercises the record-level policy without retrieving any source files.

```powershell
@'
import copy
import json
from pathlib import Path

work = Path("projects/fontes/sources/mit/ocw/18-06-linear-algebra/work.json")
record = json.loads(work.read_text(encoding="utf-8"))

def check_textbook_policy(record):
    textbooks = [source for source in record["sources"] if source["kind"] == "assigned_textbook"]
    if len(textbooks) != 2:
        raise ValueError("Expected both assigned textbook editions")
    for source in textbooks:
        if source["fetch_policy"] != "metadata_only":
            raise ValueError(source["id"])

changed = copy.deepcopy(record)
next(source for source in changed["sources"] if source["kind"] == "assigned_textbook")["fetch_policy"] = "bundle_allowed"
try:
    check_textbook_policy(changed)
except ValueError as error:
    print(f"Rejected: {error}")
else:
    raise SystemExit("Expected rejection")
check_textbook_policy(record)
print("Accepted: both assigned textbook editions are metadata_only")
'@ | python -
```
