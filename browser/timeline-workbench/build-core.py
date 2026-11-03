"""Retain original source/answers and qualify the compiled WASM artifact."""
import argparse,hashlib,json,os,re,subprocess
from pathlib import Path
B=Path(__file__).resolve().parent;R=B.parents[1];C=B/'.cache';C.mkdir(exist_ok=True)
p=argparse.ArgumentParser();p.add_argument('--bindgen',required=True,type=Path);p.add_argument('--native-profile',choices=['dev','duchy-replay'],default='dev');a=p.parse_args()
env=os.environ.copy();target=Path(env.get('CARGO_TARGET_DIR',R/'target/cargo')).resolve();env['CARGO_TARGET_DIR']=str(target);env['CARGO_TARGET_WASM32_UNKNOWN_UNKNOWN_RUSTFLAGS']='-C link-arg=--max-memory=67108864'
def run(args,log=None,cwd=R):
 result=subprocess.run(list(map(str,args)),cwd=cwd,env=env,capture_output=True)
 if log:(C/log).write_bytes(result.stdout+result.stderr)
 if result.returncode:print((result.stdout+result.stderr).decode(errors='replace')[-8000:])
 assert result.returncode==0,('Command failed',args,'See '+str(C/log)if log else result.stderr.decode(errors='replace'))
 return (result.stdout+result.stderr).decode(errors='replace')
assert subprocess.check_output([str(a.bindgen.resolve()),'--version']).decode().strip()=='wasm-bindgen 0.2.127'
run(['python',B/'verify-foundation.py'])
for manifest in [R/'Cargo.toml',B/'Cargo.toml',B/'oracle/Cargo.toml']:run(['cargo','+1.95.0','fmt','--manifest-path',manifest,'--check'])
run(['cargo','+1.95.0','clippy','--manifest-path',B/'Cargo.toml','--all-targets','--locked','--','-D','warnings'],'adapter-clippy.log')
profile=[]if a.native_profile=='dev'else['--config','profile.duchy-replay.inherits="dev"','--profile','duchy-replay']
native=run(['cargo','+1.95.0','test','--locked',*profile],'native-tests.log');assert sum(map(int,re.findall(r'test result: ok\. (\d+) passed;',native)))==79
run(['pwsh','-NoProfile','-File','tests/check-pitfall-policy.ps1'],'policy.log')
run(['cargo','+1.95.0','build','--manifest-path',B/'oracle/Cargo.toml','--locked',*profile],'oracle-build.log')
run(['python',B/'capture-original.py','--binary',target/('debug'if a.native_profile=='dev'else a.native_profile)/('duchy-original-oracle.exe'if os.name=='nt'else'duchy-original-oracle')])
for extra in [[],['--lib','--target','wasm32-unknown-unknown']]:run(['cargo','+1.95.0','build','--manifest-path',B/'Cargo.toml','--locked','--release',*extra],'build-'+('wasm'if extra else'native')+'.log')
run(['python',B/'qualify-native.py'])
for binding,name in [('nodejs','node'),('web','web')]:
 run([a.bindgen.resolve(),target/'wasm32-unknown-unknown/release/duchy_workbench.wasm','--target',binding,'--out-dir',C/name]);(C/name/'package.json').write_text(json.dumps({'type':'commonjs'if name=='node'else'module'})+'\n',encoding='utf-8',newline='\n')
run(['node',B/'qualify-wasm.cjs'],cwd=B)
data=(C/'web/duchy_workbench_bg.wasm').read_bytes()
assert b'source_id: src-wikidata-'not in data and b'fact_id: fact-'not in data,'Reviewed fixture text must remain an external data asset'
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
   flags,i=leb(i);minimum,i=leb(i);maximum,i=leb(i)if flags&1 else(None,i);mem.append((flags,minimum,maximum))
 i=end
assert len(mem)==1 and mem[0][0]==1 and mem[0][2]==1024,mem
record=json.loads((C/'native-qualification.json').read_text(encoding='utf-8'));assert json.loads((C/'wasm-qualification.json').read_text(encoding='utf-8'))=={'cases':record['cases'],'failures':[]}
record.update(status='Core qualified; browser and private delivery pending',wasm_bytes=len(data),wasm_sha256=hashlib.sha256(data).hexdigest(),memory_max_bytes=67108864,native_core_dependencies=0)
(C/'core-qualification.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(record))
