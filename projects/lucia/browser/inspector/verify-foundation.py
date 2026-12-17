"""Protect native, manuscript, policy, source and structural state in sparse checkout."""
import json,pathlib,subprocess
R=pathlib.Path(__file__).resolve().parents[2];entry='29febdc9f141a32e8c917942e543228c90c7c4d8'
paths=['Cargo.toml','Cargo.lock','crates','fixtures','CLAUDE.md','TRACKER.md','PREFACE.md','regions','scoring','sources','guides','skills','.claude','.pitfall','docs/history-boundaries.v1.json','docs/people-history-engine.md','docs/MANUSCRIPT-ARCHITECTURE.md','tests','LICENSE']
role_metadata = {
    'crates/lucia-history-core/Cargo.toml': 'implementation',
    'crates/lucia-history-cli/Cargo.toml': 'binary',
}
protected = [*paths, *[':(exclude)' + name for name in role_metadata]]
# Absent sparse manuscript paths stay protected through their index entries.
for flags in ([], ['--cached']):
    changes = subprocess.check_output(
        ['git', 'diff', *flags, '--name-only', entry, '--', *protected], cwd=R
    ).decode().splitlines()
    assert not changes, changes
for name, role in role_metadata.items():
    old = subprocess.check_output(['git', 'show', entry + ':' + name], cwd=R)
    expected = old.rstrip() + f'\n\n[package.metadata.bick]\nrole = "{role}"\n'.encode()
    staged = subprocess.check_output(['git', 'show', ':' + name], cwd=R)
    working = (R / name).read_bytes().replace(b'\r\n', b'\n')
    assert staged == working == expected, f'{name}: only the reviewed role metadata may differ'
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
print(json.dumps({'entry':entry,'native_workspace_core_cli_locks_fixtures':'unchanged except reviewed BICK metadata','chapter_manuscript_rubric_policy_structural_grants':'unchanged','verified_role_tree':roles,'sparse_checkout_supported':True}))
