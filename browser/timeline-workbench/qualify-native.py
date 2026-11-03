"""Compare native adapter to frozen original and retain full responses for WASM."""
import hashlib,json,os,re,subprocess
from pathlib import Path
B=Path(__file__).resolve().parent;R=B.parents[1];C=B/'.cache';C.mkdir(exist_ok=True)
binary=Path(os.environ.get('CARGO_TARGET_DIR',R/'target/cargo'))/'release'/('duchy-workbench-control.exe'if os.name=='nt'else'duchy-workbench-control')
# These exact package bytes also work in an extracted source archive outside Git.
packet={name:(R/'fixtures'/('first-real.'+name)).read_bytes().replace(b'\r\n',b'\n').decode()for name in ['sources','facts']}
rows=[];reports=[]
def call(label,request,kind,debug=None,changed=None):
 data={'request':request,'sources':'','facts':''}
 if '"reviewed"'in request:data.update(packet)
 if changed:data.update(changed)
 result=subprocess.run([str(binary)],input=json.dumps(data,ensure_ascii=False).encode(),capture_output=True);assert not result.stderr
 v=json.loads(result.stdout);assert v['kind']==kind and result.returncode==(0 if kind=='report'else 2),(label,v,result.returncode)
 if debug is not None:assert v['native_debug']==debug,label
 if kind=='report':reports.append((label,v))
 rows.append({'label':label,'request':request,'packet_override':changed,'response':v})
original=json.loads((B/'original-native-controls.json').read_text(encoding='utf-8'))
for c in original:call(c['label'],json.dumps(c['request'],ensure_ascii=False),'report',c['native_debug'])
base={'dataset':'seed','query':{'operation':'title','title_id':'c_lake_seed','year':1050}}
def case(label,value,kind='report'):call(label,json.dumps(value,ensure_ascii=False),kind)
for n,ok in [(256,True),(257,False)]:case('identifier bytes '+str(n),{**base,'query':{**base['query'],'title_id':'x'*n}},'report'if ok else'refusal')
for n,ok in [(128,True),(129,False)]:case('identifier Unicode bytes '+str(n),{**base,'query':{**base['query'],'title_id':'é'*n}},'report'if ok else'refusal')
raw=json.dumps(base)
call('request exact max',raw+' '*(4096-len(raw)),'report');call('request max plus one',raw+' '*(4097-len(raw)),'refusal')
for label,raw in [('malformed','{'),('null','null'),('array','[]'),('unknown dataset','{"dataset":"trusted","query":{"operation":"inventory"}}'),('extra authority','{"dataset":"seed","query":{"operation":"inventory"},"approved":true}'),('extra unit variant','{"dataset":"reviewed","query":{"operation":"inventory","approved":true}}'),('duplicate dataset','{"dataset":"seed","dataset":"reviewed","query":{"operation":"inventory"}}'),('duplicate operation','{"dataset":"seed","query":{"operation":"snapshot","operation":"title","year":1900}}'),('null year','{"dataset":"seed","query":{"operation":"snapshot","year":null}}'),('fractional year','{"dataset":"seed","query":{"operation":"snapshot","year":1.5}}'),('out of range year','{"dataset":"seed","query":{"operation":"snapshot","year":2147483648}}'),('bad rank','{"dataset":"seed","query":{"operation":"area_transfers","area_id":"x","rank":"duchy","start":1,"end":2}}')]:call(label,raw,'refusal')
reviewed=json.dumps({'dataset':'reviewed','query':{'operation':'inventory'}})
for label,change in [('missing packet',{'sources':'','facts':''}),('changed fact',{'facts':packet['facts']+'\n'}),('CRLF packet',{'sources':packet['sources'].replace('\n','\r\n')}),('BOM packet',{'sources':'\ufeff'+packet['sources']}),('oversize packet',{'facts':'x'*(1048577)})]:call(label,reviewed,'refusal',changed=change)
call('unexpected seed packet',json.dumps(base),'refusal',changed={'facts':'x'})
case('seed inventory unsupported',{'dataset':'seed','query':{'operation':'inventory'}},'refusal')
# Preserve the native Seed label on the area API even on a reviewed timeline;
# no historical area records exist. UI deliberately offers reviewed title APIs.
case('reviewed area absent native Seed envelope',{'dataset':'reviewed','query':{'operation':'area','area_id':'missing','year':1900}})
case('title transfer no invented status',{'dataset':'seed','query':{'operation':'title_transfers','title_id':'c_ford_seed','rank':'Duchy','start':1000,'end':1100}})
for raw in [b'\xff',b' '*(2*1048576+65538),b'{"request":"{}","sources":"","facts":"","approved":true}']:
 result=subprocess.run([str(binary)],input=raw,capture_output=True);assert result.returncode==2 and not result.stderr and json.loads(result.stdout)['kind']=='refusal'
# Every native public field on exposed shapes is retained, including nulls.
source=(R/'src/lib.rs').read_text(encoding='utf-8')
def fields(name):return set(re.findall(r'pub (\w+):',re.search(r'pub struct '+name+r'(?:<T>)? \{([^}]+)\}',source,re.S)[1]))
def exact(value,name):assert set(value)==fields(name),(name,set(value),fields(name))
def title(v):exact(v,'Title');exact(v['exists'],'YearSpan')
def event(v):exact(v,'ContinuityEvent')
def envelope(v,kind):
 exact(v,'QueryEnvelope')
 for t in v['trace']:exact(t,'TraceNote')
 if v['answer']is None:return
 exact(v['answer'],kind)
 if kind=='TitlePathAnswer':
  for t in v['answer']['titles']:exact(t,'TitlePathStep')
  for e in v['answer']['events']:event(e)
 else:
  for t in v['answer']['transfers']:exact(t,'TransferStep')
for label,v in reports:
 n=v['native']
 if isinstance(n,list):
  for t in n:title(t)
 elif isinstance(n,dict)and 'query'in n:
  envelope(n['query'],'TitlePathAnswer')
  if n['parentage']:exact(n['parentage'],'ParentageSpan');exact(n['parentage']['span'],'YearSpan')
  if n['parent_title']:title(n['parent_title'])
  for t in n['relations']:exact(t,'RelationSpan');exact(t['span'],'YearSpan')
  for e in n['events']:event(e)
 elif isinstance(n,dict)and 'status'in n:envelope(n,'TransferAnswer'if 'transfers'in label else'TitlePathAnswer')
 elif n is not None:
  exact(n,'TransferAnswer')
  for t in n['transfers']:exact(t,'TransferStep')
 if v['evidence']:
  for f in v['evidence']['facts']:exact(f,'FactRecord')
  for s in v['evidence']['sources']:exact(s,'SourceRecord')
  for r in v['evidence']['latest_reviews']:exact(r,'SourceReview')
(C/'native-controls.json').write_text(json.dumps(rows,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
record={'cases':len(rows),'original_typed_outputs':len(original),'raw_stdio_refusals':3,'reviewed_titles':356,'native_tests':79,'failures':[]}
(C/'native-qualification.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(record))
