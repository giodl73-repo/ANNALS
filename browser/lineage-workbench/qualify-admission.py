"""Exercise limits, YAML parser behavior and caller-custody rejection on the real adapter."""
import copy,json,os,subprocess
from pathlib import Path
B=Path(__file__).resolve().parent;R=B.parents[1];C=B/'.cache';C.mkdir(exist_ok=True)
binary=Path(os.environ.get('CARGO_TARGET_DIR',R/'target/cargo'))/'release'/('lexis-workbench-control'+('.exe' if os.name=='nt' else ''))
seed={'fixture_id':'synthetic','status':'draft','source_text_included':False,'source_text_redistribution_posture':'pointer_only'}
controls=[]
def add(name,doc=None,kind='refused',message=None,**kwargs):
 r={'document':json.dumps(seed if doc is None else doc,separators=(',',':')),'fixture_label':'supplied.yaml','operation':'validate'};r.update(kwargs);controls.append({'name':name,'request':json.dumps(r),'kind':kind,'message':message})
controls.append({'name':'request-bytes','request':'x'*1048577,'kind':'refused','message':'Request exceeds'})
add('document-bytes',document='x'*262145,message='Document exceeds')
add('label-bytes',fixture_label='x'*1025,message='Label exceeds')
add('first-selector-utf8',first='界'*86,message='selector exceeds')
add('second-selector-utf8',second='界'*86,message='selector exceeds')
language={'id':'n','label':'x','kind':'supplied','source_posture':'unverified'}
for count,kind in [(512,'report'),(513,'refused')]:
 d=copy.deepcopy(seed);d['nodes']={'languages':[language]*count};add('nodes:'+str(count),d,kind,message=None if kind=='report' else '512 nodes')
edge={'id':'e','edge_kind':'supports_claim','source_id':'n','target_id':'n','claim_type':'inference','uncertainty':'source_limited','supporting_sources':['missing'],'review_state':'draft'}
for count,kind in [(1024,'report'),(1025,'refused')]:
 d=copy.deepcopy(seed);d['relationship_edges']=[edge]*count;add('edges:'+str(count),d,kind,message=None if kind=='report' else '1024 edges')
for count,kind in [(1024,'report'),(1025,'refused')]:
 d=copy.deepcopy(seed);d['source_records']=[{'source_ref':'missing','contract_state':'candidate','may_support_claims':False}]*(count//2);d['source_links']=[{'id':'s','source_ref':'missing','contract_state':'candidate'}]*(count-count//2);add('combined-sources:'+str(count),d,kind,message=None if kind=='report' else 'source records/links')
for count,kind in [(8192,'report'),(8193,'refused')]:
 d=copy.deepcopy(seed);d['language_claims']=[[]]*count;add('sequence-items:'+str(count),d,kind,message=None if kind=='report' else '8192 sequence')
d=copy.deepcopy(seed);d['language_claims']=[{str(i):None for i in range(16384)}];add('typed-value-count',d,message='32768 values')
d=copy.deepcopy(seed);value=[]
for _ in range(26):value=[value]
d['language_claims']=value;add('typed-depth',d,message='depth 24')
for count,kind in [(256,'report'),(257,'refused')]:
 d=copy.deepcopy(seed);d['fixture_id']='x'*count;add('identifier:'+str(count),d,kind,message=None if kind=='report' else 'Identifiers exceed')
for count,kind in [(16384,'report'),(16385,'refused')]:
 d=copy.deepcopy(seed);d['status']='x'*count;add('scalar:'+str(count),d,kind,message=None if kind=='report' else 'String exceeds')
add('request-custody-override',kind='error',custody=[{'status':'accepted_for_slice'}],message='unknown field')
add('unsupported-operation',kind='error',operation='publish',message='Unsupported review')
add('unsupported-format',kind='error',operation='preview',format='html',message='Unsupported graph format')
for name,text in [('empty',''),('malformed','['),('null','null'),('multiple-documents','fixture_id: first\n---\nfixture_id: second'),('unknown-alias','*missing'),('recursive-alias','&loop [*loop]')]:add('yaml:'+name,kind='error',document=text)
prefix='fixture_id: synthetic\nstatus: draft\nsource_text_included: false\nsource_text_redistribution_posture: pointer_only\n'
add('yaml:recursive-value-alias',kind='error',document=prefix+'language_claims: &loop [*loop]\n')
add('yaml:parser-depth',kind='error',document=prefix+'language_claims: '+('['*130)+'0'+(']'*130)+'\n')
expansion=prefix+'language_claims:\n  - &a [0,0,0,0,0,0,0,0,0,0]\n'
for previous,current in zip('abcde','bcdef'):expansion+='  - &'+current+' ['+','.join('*'+previous for _ in range(10))+']\n'
add('yaml:alias-repetition',kind='error',document=expansion)

# Native aliases remain usable; we do not normalize or lexically ban YAML.
add('yaml:alias',kind='report',document='fixture_id: &name synthetic\nstatus: *name\nsource_text_included: false\nsource_text_redistribution_posture: pointer_only\n')
add('yaml:bom',kind='report',document='\ufeff'+json.dumps(seed))
d=copy.deepcopy(seed);d['unknown_field']={'extra':999999999999999999999999999};add('native-ignored-metadata',d,kind='report')
# Alias-expanded identifiers amplify native diagnostics only after typed admission.
heavy=copy.deepcopy(edge);heavy.update(id='\x01'*256,source_id='\x02'*256,target_id='\x03'*256)
text=json.dumps(seed)[:-1]+', "relationship_edges": [ REPLACE ]}'
text=text.replace('REPLACE','&edge '+json.dumps(heavy)+', '+', '.join('*edge' for _ in range(1023)))
# Anchors are YAML syntax, so use a block document instead of JSON flow syntax.
text='fixture_id: synthetic\nstatus: draft\nsource_text_included: false\nsource_text_redistribution_posture: pointer_only\nrelationship_edges:\n  - &edge '+json.dumps(heavy)+'\n'+''.join('  - *edge\n' for _ in range(1023))
add('whole-report',document=text,message='Report exceeds')
results=[]
for c in controls:
 if c['name'].startswith('yaml:') and c['kind']=='error':
  payload=json.loads(c['request']);path=C/'parser-inputs'/(c['name'].replace(':','-')+'.yaml');path.parent.mkdir(exist_ok=True);path.write_text(payload['document'],encoding='utf-8',newline='');payload['fixture_label']=path.relative_to(R).as_posix();c['request']=json.dumps(payload)
 raw=subprocess.check_output([str(binary)],input=c['request'].encode(),timeout=20).decode();r=json.loads(raw)
 assert r['kind']==c['kind'],(c['name'],r)
 if c['message']:assert c['message'] in r['message'],(c['name'],r)
 if r['kind']=='error' and r['phase']=='fixture':
  original=binary.parent.parent/os.environ.get('LEXIS_NATIVE_PROFILE','debug')/('lexis'+('.exe' if os.name=='nt' else ''))
  cli=subprocess.run([str(original),'validate',json.loads(c['request'])['fixture_label']],cwd=R,capture_output=True,timeout=20)
  assert cli.returncode==2 and cli.stdout==b'' and cli.stderr.decode()=='error: '+r['message']+'\n',(c['name'],cli.stderr,r)

 if r['kind']!='report':assert 'stdout' not in r and 'stderr' not in r,c['name']
 results.append({'name':c['name'],'request':c['request'],'native':raw})
(C/'admission-controls.json').write_text(json.dumps(results,ensure_ascii=True)+'\n',encoding='utf-8',newline='\n');print(json.dumps({'cases':len(results),'refusals':sum(c['kind']=='refused' for c in controls),'reports':sum(c['kind']=='report' for c in controls),'errors':sum(c['kind']=='error' for c in controls)}))
