#!/usr/bin/env bash
set -euo pipefail

root="$(git rev-parse --show-toplevel)"
revision=f813ee7f636ca233fa9ab93846b1b93219c1e627
tree="$(git -C "$root" rev-parse HEAD:projects/lucia)"
original_tree="$(git -C "$root" rev-parse "$revision^{tree}")"

if [[ "$tree" != "$original_tree" ]]; then
    expected=$'browser/inspector/package-site.py\nbrowser/inspector/tests/launcher-readiness.spec.js\nbrowser/inspector/tests/prototype.spec.js\nbrowser/inspector/verify-source.py\nbrowser/inspector/web/app.js\nbrowser/inspector/web/worker.js'
    changed="$(git -C "$root" diff --name-only "$original_tree" "$tree")"
    # This reviewed tree adds role metadata to the browser-qualified base.
    reviewed_role_tree=9233be976857e820b5dd6d448b679aed3a20a20b
    reviewed_bick_tree=a87e21b2eb976527ce07c2d511e4f68d03b91882
    if [[ "$changed" != "$expected" && "$tree" != "$reviewed_role_tree" && "$tree" != "$reviewed_bick_tree" ]]; then
        echo "Unexpected files in ANNALS-owned LUCIA tree: $changed" >&2
        exit 1
    fi
    owner="$(git -C "$root" rev-parse HEAD)"
    date="$(git -C "$root" show -s --format=%cI "$owner")"
    revision="$(printf 'LUCIA source from ANNALS revision %s\n' "$owner" |
        GIT_AUTHOR_NAME='ANNALS Pages' GIT_COMMITTER_NAME='ANNALS Pages' \
        GIT_AUTHOR_EMAIL='annals-pages@example.invalid' GIT_COMMITTER_EMAIL='annals-pages@example.invalid' \
        GIT_AUTHOR_DATE="$date" GIT_COMMITTER_DATE="$date" \
        git -C "$root" commit-tree "$tree" -p "$revision")"
fi

test "$(git -C "$root" rev-parse "$revision^{tree}")" = "$tree"
git -C "$root" worktree add --detach "${RUNNER_TEMP:?}/lucia-source" "$revision"
