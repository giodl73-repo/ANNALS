$ErrorActionPreference = "Stop"

function Assert-Contains {
    param(
        [Parameter(Mandatory = $true)][string]$Path,
        [Parameter(Mandatory = $true)][string]$Pattern,
        [Parameter(Mandatory = $true)][string]$Message
    )

    $text = Get-Content -Raw -Path $Path
    if ($text -notmatch $Pattern) {
        throw "$Message ($Path)"
    }
}

$repo = Split-Path -Parent $PSScriptRoot

$pitfalls = Join-Path $repo ".pitfall/duchy-pitfalls.md"
$invariants = Join-Path $repo ".pitfall/duchy-invariants.md"
$roles = Join-Path $repo ".roles/ROLE.md"
$readme = Join-Path $repo "README.md"
$graphReport = Join-Path $repo "data/staging/parentage-graph-report.md"
$interfaces = Join-Path $repo "docs/vtrace/INTERFACES.md"
$boundaries = Join-Path $repo "docs/pitfall-boundaries.v1.json"

Assert-Contains $pitfalls "DUCHY-PF-04: Valid Graph Becomes Complete Hierarchy Claim" "Missing graph-completeness pitfall"
Assert-Contains $pitfalls "DUCHY-PF-05: Game-Design Reuse Copies Source Corpus As API" "Missing game-design reuse pitfall"
Assert-Contains $pitfalls "\*\*Actor:\*\*" "Open pitfalls must name the actor"
Assert-Contains $pitfalls "\*\*Task:\*\*" "Open pitfalls must name the task"
Assert-Contains $pitfalls "\*\*Surface:\*\*" "Open pitfalls must name the surface"
Assert-Contains $pitfalls "\*\*Likely mistake:\*\*" "Open pitfalls must name the likely mistake"
Assert-Contains $pitfalls "\*\*Consequence:\*\*" "Open pitfalls must name the consequence"
Assert-Contains $pitfalls "\*\*Owner:\*\*" "Open pitfalls must name owner roles"
Assert-Contains $pitfalls "pwsh -NoProfile -File tests/check-pitfall-policy.ps1" "Open pitfalls must cite this policy test"

Assert-Contains $invariants "Hierarchy Reports Must Name Coverage Gaps" "Missing hierarchy coverage invariant"
Assert-Contains $invariants "Source-Backed Fixture Data Remains Repo-Owned" "Missing fixture ownership invariant"
Assert-Contains $roles "Source Custody Reviewer" "Missing source custody role"
Assert-Contains $roles "Game Systems Reviewer" "Missing game systems role"
Assert-Contains $roles "Query Interface Reviewer" "Missing query interface role"
Assert-Contains $roles "Graph-health publication" "Missing graph-health PITFALL gate"
Assert-Contains $roles "Portfolio reuse or dependency handoff" "Missing portfolio reuse PITFALL gate"

Assert-Contains $graphReport "titles: 356" "Graph report must preserve current title count"
Assert-Contains $graphReport "parentage_edges: 297" "Graph report must preserve current parentage edge count"
Assert-Contains $graphReport "title_edge_fill_percent: 74\.29" "Graph report must preserve edge-fill metric"
Assert-Contains $graphReport "weighted_span_coverage_percent: 59\.73" "Graph report must preserve weighted-span metric"
Assert-Contains $graphReport "temporal_parent_conflicts: 0" "Graph report must preserve conflict metric"
Assert-Contains $graphReport "snapshot_years_with_cycles: 0" "Graph report must preserve cycle metric"
Assert-Contains $graphReport "temporal forest, not one timeless duchy tree" "Graph report must state the partial hierarchy interpretation"

Assert-Contains $readme "not currently a shared portfolio dependency" "README must prevent accidental shared-dependency claims"
Assert-Contains $readme "should not copy title facts, identifiers, lineage rules, or\s+fixture formats as stable APIs" "README must block fixture/API copying"
Assert-Contains $readme "reusable timeline contract requires explicit\s+versioning, source-custody and migration rules, a downstream manifest, and\s+consumer-owned compatibility tests" "README must define reuse prerequisites"
Assert-Contains $readme "No commercial-game data, mechanics, or clone behavior" "README must keep game-design boundaries"
Assert-Contains $readme "No claim that the seed fixtures are authoritative history" "README must keep historical authority boundary"
Assert-Contains $interfaces "trace" "VTRACE interfaces must preserve traceability language"
Assert-Contains $interfaces "Graph-health interfaces must publish edge fill, weighted span coverage" "Interfaces must block complete-hierarchy overclaims"
Assert-Contains $interfaces "DUCHY fixtures, identifiers, reviewed facts, and lineage rules are not a\s+shared API" "Interfaces must block fixture/API copying"

Assert-Contains $boundaries '"schema": "pitfall-boundaries\.v1"' "Missing pitfall boundary manifest schema"
Assert-Contains $boundaries "valid-graph-is-not-complete-hierarchy" "Missing graph completeness boundary"
Assert-Contains $boundaries "fixtures-are-not-a-shared-api" "Missing fixture API boundary"
Assert-Contains $boundaries "consumer-owned compatibility tests" "Boundary manifest must require consumer-owned compatibility tests"

Write-Output "DUCHY PITFALL policy checks passed."
