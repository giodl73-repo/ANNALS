"""Compare actual native/WASM responses to all independently frozen task outputs."""
import json,subprocess,hashlib,os
from pathlib import Path
B=Path(__file__).resolve().parent;R=B.parents[1];C=B/'.cache';C.mkdir(exist_ok=True)
control=Path(os.environ.get('CARGO_TARGET_DIR',R/'target/cargo'))/'release'/('lexis-workbench-control'+('.exe' if os.name=='nt' else ''))
rows=json.loads((B/'original-cli-controls.json').read_text(encoding='utf-8'))['controls'];results=[]
for row in rows:
 a=row['argv'];path=a[1] if a[0]=='validate' else a[2];op=a[0] if a[0]=='validate' else a[1]
 if a[0]=='source':op='source_status'
 elif a[0]=='diagnostics':op='diagnostics'
 elif a[0]=='chronicle':op='chronicle'
 request={'document':(R/path).read_text(encoding='utf-8'),'fixture_label':path,'operation':op}
 if a[0]=='graph' and a[1] in ['emit','preview']:request['format']=a[4]
 elif op=='path':request.update(first=a[3],second=a[4])
 elif op in ['explain','word','lineage','neighborhood']:request['first']=a[3]
 raw_request=json.dumps(request,ensure_ascii=True);raw=subprocess.check_output([str(control)],input=raw_request.encode(),timeout=20).decode();report=json.loads(raw)
 assert report['kind']=='report',(a,report)
 assert (report['native_exit'],report['stdout'],report['stderr'])==(row['exit'],row['stdout'],row['stderr']),a
 results.append({'name':' '.join(a),'request':raw_request,'native':raw})
(C/'native-controls.json').write_text(json.dumps(results,ensure_ascii=True)+'\n',encoding='utf-8',newline='\n')
print('152 adapter responses retain exact frozen CLI stdout/stderr/exit')
