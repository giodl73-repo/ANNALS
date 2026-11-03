"""Rebuild every delivered source byte outside Git under a fresh native profile."""
import argparse,hashlib,json,os,re,subprocess,tempfile,zipfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--bindgen',required=True,type=Path);a=p.parse_args();B=Path(__file__).resolve().parent;R=B.parents[1];C=B/'.cache'
env=os.environ.copy();env.setdefault('CARGO_TARGET_DIR',str(R/'target/cargo'));env.pop('LEXIS_URL',None);env.pop('LEXIS_SITE_DIR',None)
expected={name:json.loads((C/name).read_text(encoding='utf-8')) for name in ['native-controls.json','admission-controls.json']}
with tempfile.TemporaryDirectory(prefix='lexis delivered source ') as tmp:
 tmp=Path(tmp).resolve();assert tmp.parent==Path(tempfile.gettempdir()).resolve()
 with zipfile.ZipFile(R/'target/lineage-release/LEXIS/source.zip') as archive:
  for member in archive.namelist():assert not Path(member).is_absolute() and '..' not in Path(member).parts and '\\' not in member,member
  archive.extractall(tmp)
 root=tmp/'LEXIS-source';record=json.loads((root/'.source-record.json').read_text(encoding='utf-8'))
 assert not list(root.rglob('.git'));assert subprocess.run(['git','rev-parse','--show-toplevel'],cwd=root,capture_output=True).returncode!=0
 assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}=={f['path'] for f in record['files']}|{'.source-record.json'}
 for f in record['files']:assert hashlib.sha256((root/f['path']).read_bytes()).hexdigest()==f['sha256'],f['path']
 for path in root.rglob('*.rs'):path.touch()
 def run(argv,cwd=root,log='source-build.log'):
  result=subprocess.run(list(map(str,argv)),cwd=cwd,env=env,capture_output=True);(C/log).write_bytes(result.stdout+result.stderr);assert result.returncode==0,f'See {C/log}';return result.stdout.decode('utf-8',errors='replace')
 run(['python',root/'browser/lineage-workbench/build-preview.py','--bindgen',a.bindgen.resolve(),'--native-profile','lexis-replay'])
 companion=root/'browser/lineage-workbench';cache=companion/'.cache'
 for name in expected:assert json.loads((cache/name).read_text(encoding='utf-8'))==expected[name],name
 for name,count in [('native-wasm.json',152),('admission-wasm.json',35)]:assert json.loads((cache/name).read_text(encoding='utf-8'))=={'cases':count,'failures':[]}
 native=(cache/'native-tests.log').read_text(encoding='utf-8');assert sum(map(int,re.findall(r'test result: ok\. (\d+) passed;',native)))==56;(C/'source-native.log').write_text(native,encoding='utf-8',newline='\n')
 npm='npm.cmd' if os.name=='nt' else 'npm';run([npm,'ci','--ignore-scripts'],cwd=companion,log='source-npm.log')
 result=json.loads(run(['node','node_modules/@playwright/test/cli.js','test','workbench.spec.js','--reporter=json'],cwd=companion,log='source-browser.log'));stats=result['stats'];assert stats['expected']==17 and not any(stats.get(k,0) for k in ['unexpected','flaky','skipped']),stats
 (C/'source-replay.json').write_text(json.dumps({'commit':record['commit'],'source_files':len(record['files']),'native_tests':56,'original_tests_retained':53,'original_cli_controls':152,'complete_native_wasm_reports':152,'admission_cases':35,'browser_checks':17,'custody_records':109,'cargo_profile':'lexis-replay','temporary_root_outside_git':str(root),'binary_identity_claim':False,'scope':'Exact committed source; native CLI and full WASM output parity; browser task rebuilt outside Git under a distinct native profile.'},indent=2)+'\n',encoding='utf-8',newline='\n')
 print('Outside-Git source replay passed')
