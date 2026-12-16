"""Protect native, manuscript, policy, source and structural state in sparse checkout."""
import json,pathlib,subprocess
R=pathlib.Path(__file__).resolve().parents[2];entry='29febdc9f141a32e8c917942e543228c90c7c4d8'
paths=['Cargo.toml','Cargo.lock','crates','fixtures','CLAUDE.md','TRACKER.md','PREFACE.md','regions','scoring','sources','guides','skills','.claude','.pitfall','docs/history-boundaries.v1.json','docs/people-history-engine.md','docs/MANUSCRIPT-ARCHITECTURE.md','tests','LICENSE']
changes=subprocess.check_output(['git','diff','--name-only',entry,'--',*paths],cwd=R).decode().splitlines();assert not changes,changes
# Compare the commit/index/working state; absent sparse manuscript paths stay
# protected by unchanged index entries rather than needing duplicate checkouts.
assert not subprocess.check_output(['git','diff','--cached','--name-only',entry,'--',*paths],cwd=R).strip()
def role_tree(ref):
    return subprocess.check_output(
        ['git', 'rev-parse', f'{ref}:.roles'], cwd=R, text=True
    ).strip()

reviewed_role_tree = '1134342b28dca96115f13cee88c8c8997fa4a864'
roles = role_tree('HEAD')
assert roles in (role_tree(entry), reviewed_role_tree), 'Unreviewed LUCIA role tree'
for flags in ([], ['--cached']):
    assert not subprocess.check_output(
        ['git', 'diff', *flags, '--name-only', 'HEAD', '--', '.roles'], cwd=R
    ).strip(), 'Local LUCIA role changes are outside the reviewed tree'
old_readme=subprocess.check_output(['git','show',entry+':README.md'],cwd=R).decode();assert(R/'README.md').read_text(encoding='utf-8').startswith(old_readme),'Only a scoped README append is allowed'
print(json.dumps({'entry':entry,'native_workspace_core_cli_locks_fixtures':'unchanged','chapter_manuscript_rubric_policy_structural_grants':'unchanged','verified_role_tree':roles,'sparse_checkout_supported':True}))
