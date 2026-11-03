"""Build actual private review WASM and qualify original task/admission semantics."""
import argparse,hashlib,json,os,re,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--bindgen',required=True,type=Path);p.add_argument('--native-profile',default='dev',choices=['dev','lexis-replay']);a=p.parse_args()
B=Path(__file__).resolve().parent;R=B.parents[1];C=B/'.cache';C.mkdir(exist_ok=True)
env=os.environ.copy();target=Path(env.get('CARGO_TARGET_DIR',R/'target/cargo')).resolve();env['CARGO_TARGET_DIR']=str(target);env['CARGO_TARGET_WASM32_UNKNOWN_UNKNOWN_RUSTFLAGS']='-C link-arg=--max-memory=67108864'
def run(args,log=None):
 if log:
  result=subprocess.run(list(map(str,args)),cwd=R,env=env,capture_output=True);(C/log).write_bytes(result.stdout+result.stderr);assert result.returncode==0,f'See {C/log}';return (result.stdout+result.stderr).decode('utf-8',errors='replace')
 subprocess.run(list(map(str,args)),cwd=R,env=env,check=True)
assert subprocess.check_output([str(a.bindgen.resolve()),'--version']).decode().strip()=='wasm-bindgen 0.2.127'
native_profile=[] if a.native_profile=='dev' else ['--config','profile.lexis-replay.inherits="dev"','--profile','lexis-replay']
env['LEXIS_NATIVE_PROFILE']='debug' if a.native_profile=='dev' else a.native_profile
run(['python',B/'verify-foundation.py'])
tests=run(['cargo','+1.95.0','test','--workspace','--locked',*native_profile],'native-tests.log');assert sum(map(int,re.findall(r'test result: ok\. (\d+) passed;',tests)))==56
run(['cargo','+1.95.0','build','-p','lexis-cli','--locked',*native_profile])
suffix='.exe' if os.name=='nt' else ''
run(['python',B/'capture-original.py','--binary',target/env['LEXIS_NATIVE_PROFILE']/('lexis'+suffix)])
for extra in [[],['--lib','--target','wasm32-unknown-unknown']]:run(['cargo','+1.95.0','build','--manifest-path',B/'Cargo.toml','--release','--locked',*extra])
run(['python',B/'qualify-core.py']);run(['python',B/'qualify-admission.py'])
for binding in ['nodejs','web']:
 dest=C/('node' if binding=='nodejs' else 'web');run([a.bindgen.resolve(),target/'wasm32-unknown-unknown/release/lexis_lineage_workbench.wasm','--target',binding,'--out-dir',dest]);(dest/'package.json').write_text(json.dumps({'type':'commonjs' if binding=='nodejs' else 'module'})+'\n',encoding='utf-8',newline='\n')
run(['node',B/'qualify-wasm.cjs'])
for name,count in [('native-wasm.json',152),('admission-wasm.json',35)]:assert json.loads((C/name).read_text(encoding='utf-8'))=={'cases':count,'failures':[]}
data=(C/'web/lexis_lineage_workbench_bg.wasm').read_bytes()
def leb(i):
 value=shift=0
 while True:
  byte=data[i];i+=1;value|=(byte&127)<<shift
  if not byte&128:return value,i
  shift+=7
i=8;mem=[]
while i<len(data):
 section=data[i];i+=1;size,i=leb(i);end=i+size
 if section==5:
  count,i=leb(i)
  for _ in range(count):
   flags,i=leb(i);minimum,i=leb(i);maximum,i=leb(i) if flags&1 else (None,i);mem.append((flags,minimum,maximum))
 i=end
assert len(mem)==1 and mem[0][0]==1 and mem[0][2]==1024,mem
record={'status':'Native/WASM task and35 admission outcomes qualified; browser/private delivery gates remain open','native_tests':56,'original_tests_retained':53,'full_cli_native_wasm_reports':152,'admission_cases':35,'custody_records':109,'shared_native_dependency_versions_retained':17,'wasm_bytes':len(data),'wasm_sha256':hashlib.sha256(data).hexdigest(),'actual_memory_max_bytes':67108864}
(C/'core-qualification.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(record))
