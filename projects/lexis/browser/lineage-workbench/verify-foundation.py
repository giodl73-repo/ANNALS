"""Guard original native bodies, fixture/custody/history/pins/grants and frozen CLI."""
import json,hashlib
from pathlib import Path
B=Path(__file__).resolve().parent;R=B.parents[1];record=json.loads((B/'native-foundation.json').read_text(encoding='utf-8'))
for row in record['files']:
 if row['path'] in record['mutable_docs']:continue
 data=(R/row['path']).read_bytes().replace(b'\r\n',b'\n')
 if row['path']=='crates/lexis-cli/src/lib.rs':
  assert data.startswith(b'pub mod portable;\n\n');data=data.removeprefix(b'pub mod portable;\n\n')
 elif row['path']=='crates/lexis-cli/Cargo.toml':
  suffix=b'\n[package.metadata.bick]\nrole = "implementation"\n'
  assert data.endswith(suffix);data=data.removesuffix(suffix)
 elif row['path']=='docs/vtrace/CHANGE_CONTROL.md':data=data.split(b'\n\n## Active implementation follow-up: portable review boundary')[0]
 assert hashlib.sha256(data).hexdigest()==row['content_sha256'],row['path']
assert hashlib.sha256((B/'original-cli-controls.json').read_bytes()).hexdigest()==record['frozen_cli_sha256']
print('589 original file bodies protected, 2 mutable entry docs; frozen152 unchanged')
