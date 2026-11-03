"""Capture existing CLI task outputs before any portability extraction."""
import argparse,hashlib,json,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--binary',required=True,type=Path);a=p.parse_args()
B=Path(__file__).resolve().parent;R=B.parents[1];binary=a.binary.resolve();rows=[]
frozen=B/'original-cli-controls.json'
paths=json.loads(frozen.read_text(encoding='utf-8'))['fixture_paths'] if frozen.exists() else subprocess.check_output(['git','ls-files','fixtures/planned/**/fixture.yaml'],cwd=R,text=True).splitlines()+['fixtures/generated/scribere-family/fixture.yaml']
def run(argv):
 result=subprocess.run([str(binary),*argv],cwd=R,capture_output=True,timeout=20)
 return {'exit':result.returncode,'stdout':result.stdout.decode('utf-8'),'stderr':result.stderr.decode('utf-8')}
def capture(argv):
 value=run(argv);rows.append(dict(argv=argv,**value));return value
for path in paths:
 commands=[['validate',path],['graph','emit',path,'--format','json'],['graph','emit',path,'--format','dot'],['graph','preview',path,'--format','json'],['graph','preview',path,'--format','dot'],['graph','summary',path],['graph','inspect',path],['source','status',path],['fixture','readiness',path],['fixture','review',path],['diagnostics','explain',path],['chronicle','preview',path]]
 graph=None
 for argv in commands:
  result=capture(argv)
  if argv[:2]==['graph','preview'] and argv[-1]=='json' and result['exit']==0:graph=json.loads(result['stdout'])
 if graph and graph['nodes']:
  nodes=graph['nodes'];start=nodes[0]['id'];end=nodes[-1]['id'];word=next((n['id'] for n in nodes if n['record_class']=='Wordform'),start)
  for argv in [['graph','path',path,start,end],['graph','path',path,'missing:start',end],['graph','explain',path,start],['graph','explain',path,'missing:claim'],['trace','word',path,word],['trace','lineage',path,word],['trace','neighborhood',path,start]]:capture(argv)
  if graph['edges']:capture(['graph','explain',path,graph['edges'][0]['id']])
record={'schema':'lexis.original-cli-controls.v1','baseline':'740d221478f98e7119803d93361bdfaaed560a42','scope':'Existing native fixture validation, graph/trace/source/readiness/diagnostics/chronicle outputs before portable extraction. Preview remains preview; custody remains repository-owned. No source acceptance or release promotion.','fixture_paths':paths,'controls':rows}
text=json.dumps(record,ensure_ascii=True,indent=2)+'\n';dest=B/'original-cli-controls.json'
if dest.exists():assert dest.read_text(encoding='utf-8')==text,'Original task output drift'
else:dest.write_text(text,encoding='utf-8',newline='\n')
print(json.dumps({'fixtures':len(paths),'controls':len(rows),'bytes':len(text.encode()),'sha256':hashlib.sha256(text.encode()).hexdigest()}))
