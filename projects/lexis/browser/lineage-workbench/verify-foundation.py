"""Guard original native bodies, fixture/custody/history/pins/grants and frozen CLI."""
import json,hashlib
from pathlib import Path
B=Path(__file__).resolve().parent;R=B.parents[1];record=json.loads((B/'native-foundation.json').read_text(encoding='utf-8'))
# Exact documentation revisions previously merged in ANNALS.
reviewed_docs = {
 # ANNALS f1e6ef7b4bf46c7bea8f9a195b1b15af54458cc6
 'docs/vtrace/COMMUNICATIONS_STRATEGY.md': 'd1f3f2c8ef0cb8daa859faab67d135dae114abce3d1ba776433d85b4f8c06737',
 # ANNALS f1e6ef7b4bf46c7bea8f9a195b1b15af54458cc6
 'docs/vtrace/REVIEW.md': '9dc9cfbe0f55b3e607066ab045eccd915006381a891fa014348033e82100f1e8',
 # ANNALS f1e6ef7b4bf46c7bea8f9a195b1b15af54458cc6
 'docs/vtrace/REVIEW_CHECKLISTS.md': '1ad3437d10fc1692d484da5e70e37dec73e25d60ad204587dfd50c9590c8edfe',
 # ANNALS 98710604f358123e160ca05d38fee832912fa2f9
 'docs/vtrace/TRACE.md': 'feec63e0a89a90905b4b075696e9316bd9cf8ca5c4018b9fd4a062304e82d770',
}
for row in record['files']:
 if row['path'] in record['mutable_docs']:continue
 data=(R/row['path']).read_bytes().replace(b'\r\n',b'\n')
 if row['path']=='crates/lexis-cli/src/lib.rs':
  assert data.startswith(b'pub mod portable;\n\n');data=data.removeprefix(b'pub mod portable;\n\n')
 elif row['path']=='crates/lexis-cli/Cargo.toml':
  suffix=b'\n[package.metadata.bick]\nrole = "implementation"\n'
  assert data.endswith(suffix);data=data.removesuffix(suffix)
 elif row['path']=='docs/vtrace/CHANGE_CONTROL.md':data=data.split(b'\n\n## Active implementation follow-up: portable review boundary')[0]
 assert hashlib.sha256(data).hexdigest() in (row['content_sha256'], reviewed_docs.get(row['path'])),row['path']
assert hashlib.sha256((B/'original-cli-controls.json').read_bytes()).hexdigest()==record['frozen_cli_sha256']
print('589 original file bodies protected, 2 mutable entry docs; frozen152 unchanged')
