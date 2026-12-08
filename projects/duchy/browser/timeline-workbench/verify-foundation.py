"""Retain original code, tests, accepted data, staging records, policy and grants."""
import hashlib,json,tomllib
from pathlib import Path
B=Path(__file__).resolve().parent;R=B.parents[1];record=json.loads((B/'native-foundation.json').read_text(encoding='utf-8'))
for row in record['files']:
 if row['path'] in record['mutable_docs']:continue
 data=(R/row['path']).read_bytes().replace(b'\r\n',b'\n')
 assert hashlib.sha256(data).hexdigest()==row['normalized_sha256'],row['path']
assert not any(tomllib.loads((R/'Cargo.toml').read_text(encoding='utf-8')).get(k)for k in ['dependencies','dev-dependencies','build-dependencies'])
assert len(tomllib.loads((R/'Cargo.lock').read_text(encoding='utf-8'))['package'])==1
if 'frozen_native_sha256' in record:assert hashlib.sha256((B/'original-native-controls.json').read_bytes()).hexdigest()==record['frozen_native_sha256']
print(f"Original {len(record['files'])-len(record['mutable_docs'])} bodies retained; root dependencies unchanged")
