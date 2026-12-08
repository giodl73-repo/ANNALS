"""Assemble a private local preview from exact source blobs or delivered ZIP."""
import hashlib,json,os,shutil,subprocess
from pathlib import Path
B=Path(__file__).resolve().parent;R=B.parents[1];S=R/'target/timeline-preview/DUCHY';C=B/'.cache';record=R/'.source-record.json'
gitless=record.exists()
if gitless:head=json.loads(record.read_text(encoding='utf-8'))['commit'];dirty=False
else:head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip();dirty=bool(subprocess.check_output(['git','status','--porcelain'],cwd=R))
def source(path):return (R/path).read_bytes()if gitless else subprocess.check_output(['git','show',head+':'+path],cwd=R)
if S.exists():assert S.resolve().parent==R.resolve()/'target/timeline-preview';shutil.rmtree(S)
S.mkdir(parents=True)
for path in (B/'web').iterdir():
 data=path.read_bytes()if dirty or gitless else source(path.relative_to(R).as_posix());(S/path.name).write_bytes(data)
shutil.copytree(C/'web',S/'pkg');(S/'data').mkdir()
packet={}
for name in ['sources','facts']:
 data=source('fixtures/first-real.'+name);(S/'data'/('first-real.'+name)).write_bytes(data);packet[name]={'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
# Native readonly report writes only this owned preview output, never accepted fixtures.
args=['cargo','+1.95.0','run','--locked','--bin','duchy-import','--','parentage-graph-report',S/'data/first-real.sources',S/'data/first-real.facts',S/'data/parentage-graph-report.md']
result=subprocess.run(list(map(str,args)),cwd=R,capture_output=True);(C/'graph-build.log').write_bytes(result.stdout+result.stderr);assert result.returncode==0,result.stderr.decode(errors='replace')
graph=(S/'data/parentage-graph-report.md').read_text(encoding='utf-8');summary=graph.split('## Interpretation')[0].strip();packet.update(commit=head,graph_summary=summary,graph_sha256=hashlib.sha256((S/'data/parentage-graph-report.md').read_bytes()).hexdigest(),boundary='Existing accepted fixture bytes, separately scoped data. Stored reviews are not fresh human approval. See SOURCE-SCOPE.md and original source-specific rights.')
(S/'data/packet.json').write_text(json.dumps(packet,indent=2)+'\n',encoding='utf-8',newline='\n')
(S/'data/rights').mkdir()
for name in ['IMPORT_POLICY.md','SOURCE_SCHEMA.md','CONFIDENCE_MODEL.md','REVIEW_GATE.md']:(S/'data/rights'/name).write_bytes(source('docs/vtrace/source-custody/'+name))
(S/'data/LICENSE').write_bytes(source('LICENSE'))
(S/'data/RIGHTS.md').write_bytes((B/'SOURCE-SCOPE.md').read_bytes()if dirty or gitless else source('browser/timeline-workbench/SOURCE-SCOPE.md'))
(S/'reviewed-data.zip').write_text('Development preview only. Complete separately scoped data package requires package-private.py.\n',encoding='utf-8')
for name,path in [('LICENSE','LICENSE'),('BUILD.md','browser/timeline-workbench/BUILD.md'),('SOURCE-SCOPE.md','browser/timeline-workbench/SOURCE-SCOPE.md')]:
 p=R/path;(S/name).write_bytes(p.read_bytes()if dirty or gitless else source(path))
core=json.loads((C/'core-qualification.json').read_text(encoding='utf-8'));(S/'build.json').write_text(json.dumps({'commit':head,'dirty':dirty,'status':'Development preview; private source/package/delivery qualification pending','core':core},indent=2)+'\n',encoding='utf-8',newline='\n')
(S/'source.zip').write_text('Development preview only. Complete committed source requires package-private.py.\n',encoding='utf-8');(S/'licenses.html').write_text('<!doctype html><meta charset="utf-8"><title>Development notices</title><p>Development preview. Complete notices require package-private.py. <a href="LICENSE">Original split license</a> · <a href="SOURCE-SCOPE.md">Source/data scope</a></p>',encoding='utf-8')
print(S)
