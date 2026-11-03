"""Stage private development preview; not a qualified demo/source package."""
import argparse,hashlib,json,shutil,subprocess,zipfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--bindgen',required=True,type=Path);p.add_argument('--native-profile',default='dev',choices=['dev','lexis-replay']);a=p.parse_args();B=Path(__file__).resolve().parent;R=B.parents[1];S=R/'target/lineage-prototype/LEXIS'
subprocess.run(['python',str(B/'build-core.py'),'--bindgen',str(a.bindgen.resolve()),'--native-profile',a.native_profile],cwd=R,check=True)
if S.exists():assert S.resolve().is_relative_to(R/'target');shutil.rmtree(S)
shutil.copytree(B/'web',S);shutil.copytree(B/'.cache/web',S/'pkg');(S/'examples').mkdir()
for name,folder in [('accepted','golden-scribere-slice'),('candidate','pie-root-mini-slice'),('blocked','negative-borrowing-descent')]:shutil.copyfile(R/f'fixtures/planned/{folder}/fixture.yaml',S/f'examples/{name}.yaml')
for name,source in [('LICENSE',R/'LICENSE'),('BUILD.md',B/'BUILD.md')]:shutil.copyfile(source,S/name)
shutil.copyfile(B/'SOURCE-SCOPE.md',S/'SOURCE-SCOPE.md')
(S/'licenses.html').write_text('<!doctype html><meta charset="utf-8"><h1>Development preview</h1><p>Full dependency/runtime notices are supplied only by package-private.py before admission.</p><a href="LICENSE">Original grants</a>',encoding='utf-8')
record_path=R/'.source-record.json'
if record_path.exists():
 record=json.loads(record_path.read_text(encoding='utf-8'));head=record['commit'];dirty=False;paths=[f['path'] for f in record['files']]+['.source-record.json']
 for f in record['files']:assert hashlib.sha256((R/f['path']).read_bytes()).hexdigest()==f['sha256'],f['path']
else:
 paths=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=R).decode().split('\0');head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip();dirty=bool(subprocess.check_output(['git','status','--porcelain'],cwd=R))
 if not dirty:
  for name in ['index.html','style.css','app.js','worker.js']:(S/name).write_bytes(subprocess.check_output(['git','show',head+':browser/lineage-workbench/web/'+name],cwd=R))
  (S/'LICENSE').write_bytes(subprocess.check_output(['git','show',head+':LICENSE'],cwd=R))
with zipfile.ZipFile(S/'source.zip','w',zipfile.ZIP_DEFLATED) as archive:
 for path in sorted(filter(None,paths)):
  if (R/path).is_file():archive.write(R/path,'LEXIS/'+path)
(S/'build.json').write_text(json.dumps({'commit':head,'dirty':dirty,'status':'Development preview; full source/notices/replay/authenticated delivery gates open','source_sha256':hashlib.sha256((S/'source.zip').read_bytes()).hexdigest(),'wasm_sha256':hashlib.sha256((S/'pkg/lexis_lineage_workbench_bg.wasm').read_bytes()).hexdigest()},indent=2)+'\n',encoding='utf-8',newline='\n');print(S)
