const $=id=>document.getElementById(id);
const encoder=new TextEncoder(),decoder=new TextDecoder('utf-8',{fatal:true,ignoreBOM:true});
const MAX_BYTES=262144;
let source='',label='repository example',undo=null,opened=null,rejected=null,reading=false,sourceEpoch=0;
let worker,ready=false,busy=false,job=0,workerTimer,rawReport='',findingsRaw='',errorRaw='';
function update(){
  $('check').disabled=!ready||busy||reading;$('cancel').disabled=!busy;
  $('undo').disabled=undo===null;$('restore').disabled=!opened;
  $('save-original').disabled=!opened;$('save-rejected').disabled=!rejected;
  $('save-findings').disabled=!findingsRaw;$('save-error').disabled=!errorRaw;$('save-report').disabled=!rawReport;
  $('document-label').textContent=label;
}
function clearResults(message='Input changed. Check the current YAML to refresh findings.'){
  rawReport=findingsRaw=errorRaw='';$('summary').replaceChildren();$('native-output').textContent='';$('native-error').textContent='';$('graph-section').hidden=true;$('nodes-body').replaceChildren();$('edges-body').replaceChildren();
  $('raw').textContent='No report yet.';$('result-status').textContent=message;update();
}
function stopWorker(message){job++;clearTimeout(workerTimer);worker?.terminate();ready=busy=false;$('engine-status').textContent=message;update();}
function engineFailure(message){stopWorker('Rust engine unavailable. Restart to retry.');clearResults(message);}
function restart(){
  stopWorker('Loading Rust engine…');const current=new Worker(new URL('./worker.js',import.meta.url),{type:'module'});worker=current;
  workerTimer=setTimeout(()=>{if(worker===current)engineFailure('Engine startup timed out. Current/original input and source downloads remain available.');},15000);
  current.onerror=()=>{if(worker===current)engineFailure('Rust worker failed. Inputs are retained; restart or use the native CLI.');};
  current.onmessage=({data})=>{
    if(worker!==current)return;
    if(data.type==='ready'){clearTimeout(workerTimer);ready=true;$('engine-status').textContent='Rust engine ready · input stays in this tab';update();return;}
    if(data.type==='failed'&&(data.id===undefined||data.id===job)){engineFailure(data.message||'Rust worker failed.');return;}
    if(data.type==='result'&&data.id===job){clearTimeout(workerTimer);busy=false;render(data.report);update();}
  };
}
function invalidateSource(){sourceEpoch++;reading=false;if(busy){stopWorker('Cancelling older computation…');restart();}clearResults();return sourceEpoch;}
function setSource(text,name,{remember=true}={}){
  if(remember)undo={source,label};source=text;label=name;const area=$('document');area.value=text;area.setSelectionRange(0,0);area.scrollTop=0;update();
}
function count(value,label){return `${value} ${label}${value===1?'':'s'}`;}
function text(tag,value,className){const el=document.createElement(tag);el.textContent=value;if(className)el.className=className;return el;}
function row(body,values,id){const tr=document.createElement('tr');const cell=document.createElement('td');const use=text('button',id);use.onclick=()=>{invalidateSource();$('first').value=id;update();};cell.append(use);tr.append(cell);for(const value of values)tr.append(text('td',value??'not supplied'));body.append(tr);}
function graphView(raw){
 let graph;try{graph=JSON.parse(raw);}catch{return;}
 if(!Array.isArray(graph.nodes)||!Array.isArray(graph.edges))return;
 $('graph-section').hidden=false;$('graph-status').textContent=`Native posture: ${graph.graph_output_posture} · ${graph.nodes.length} nodes · ${graph.edges.length} edges · native validation_error_count: ${graph.validation_error_count}. This native count may include non-error diagnostics; validation is not publication.`;
 for(const n of graph.nodes)row($('nodes-body'),[n.label,n.record_class,`${n.claim_type??'not supplied'} / ${n.uncertainty??'not supplied'}`,n.source_posture],n.id);
 for(const e of graph.edges)row($('edges-body'),[`${e.source_id} → ${e.target_id}`,e.edge_kind,`${e.claim_type} / ${e.uncertainty}`,e.review_state,(e.supporting_sources??[]).join(', ')],e.id);
}
function render(raw){
 let report;try{report=JSON.parse(raw);}catch{engineFailure('Rust returned an unreadable report.');return;}
 clearResults();rawReport=raw;$('raw').textContent=raw;
 if(report.kind!=='report'){$('result-status').textContent=`${report.kind==='refused'?'Browser limit':'Native input error'}: ${report.message}`;update();return;}
 findingsRaw=report.stdout;errorRaw=report.stderr;$('native-output').textContent=findingsRaw;$('native-error').textContent=errorRaw;
 $('result-status').textContent=`${report.operation} · native exit ${report.native_exit} · ${report.has_errors?'fixture has native errors':'no native fixture errors'}. Preview and source-custody gates remain separate from operation success.`;
 $('summary').append(text('span',report.has_errors?'FIXTURE ERRORS':'NATIVE CHECKS PASS',`badge ${report.has_errors?'error':''}`));
 if(['preview','emit'].includes(report.operation)&&$('format').value==='json')graphView(findingsRaw);
 update();$('findings-title').focus();
}
for(const name of ['operation','first','second','format'])$(name).oninput=()=>invalidateSource();
$('document').oninput=()=>{invalidateSource();undo={source,label};source=$('document').value;label='edited current YAML';update();};
$('document').onkeydown=event=>{if((event.ctrlKey||event.metaKey)&&event.key==='Enter'){event.preventDefault();$('check').click();}};
$('check').onclick=()=>{
  if(!ready||busy||reading)return;clearResults('Running native Rust checks…');
  if(encoder.encode(source).length>MAX_BYTES){$('result-status').textContent='Browser limit: document exceeds 256 KiB. Current input is retained; use the native CLI for larger documents.';return;}
  busy=true;const id=++job;update();workerTimer=setTimeout(()=>{if(job===id&&busy)engineFailure('Computation timed out. Inputs retained; restart the engine or use the native CLI.');},10000);
  worker.postMessage({id,request:JSON.stringify({document:source,fixture_label:'opened-fixture.yaml',operation:$('operation').value,first:$('first').value,second:$('second').value,format:$('format').value})});
};
$('cancel').onclick=()=>{stopWorker('Computation cancelled.');clearResults('Computation cancelled; no result from that run is shown.');restart();};
$('restart').onclick=()=>{clearResults('Engine restarted. Check the current YAML to refresh findings.');restart();};
$('undo').onclick=()=>{if(!undo)return;invalidateSource();const old=undo;undo=null;setSource(old.source,old.label,{remember:false});};
$('restore').onclick=()=>{if(!opened)return;invalidateSource();setSource(opened.text,opened.name);};
$('file').onchange=async event=>{
  const file=event.target.files[0];event.target.value='';if(!file)return;
  const epoch=invalidateSource();reading=true;rejected=null;$('file-status').textContent=`Reading ${file.name}…`;update();let timer;
  try{
    if(file.size>MAX_BYTES)throw new Error('File exceeds 256 KiB. Use the native CLI for larger documents.');
    const bytes=await Promise.race([file.arrayBuffer(),new Promise((_,reject)=>{timer=setTimeout(()=>reject(new Error('File read timed out.')),8000);})]);
    if(epoch!==sourceEpoch)return;const value=decoder.decode(bytes);
    opened={name:file.name,file,text:value};setSource(value,file.name);$('original-status').textContent=`Original file: ${file.name} · ${file.size} exact bytes, retained independently of edits.`;
    $('file-status').textContent=`Opened ${file.name}. Check its current YAML.`;
  }catch(error){if(epoch!==sourceEpoch)return;rejected=file;$('file-status').textContent=`Could not open ${file.name}: ${error.message} Previous document retained. Rejected bytes remain downloadable.`;}
  finally{clearTimeout(timer);if(epoch===sourceEpoch){reading=false;update();}}
};
async function loadExample(initial=false){
  const epoch=invalidateSource();reading=true;update();const name=$('example').value;
  const controller=new AbortController(),timeout=setTimeout(()=>controller.abort(),8000);
  try{const response=await fetch(`examples/${name}.yaml`,{cache:'no-store',signal:controller.signal});if(!response.ok)throw new Error('Example could not be loaded.');const bytes=await response.arrayBuffer();if(bytes.byteLength>MAX_BYTES)throw new Error('Example exceeds 256 KiB.');const value=decoder.decode(bytes);if(epoch!==sourceEpoch)return;setSource(value,`repository fixture · ${name}`,{remember:!initial});$('file-status').textContent='Repository fixture loaded. Custody and preview posture are retained; no references are fetched.';}
  catch(error){if(epoch===sourceEpoch)$('file-status').textContent=`Could not load example: ${error.message}. Previous document retained.`;}
  finally{clearTimeout(timeout);if(epoch===sourceEpoch){reading=false;update();}}
}
$('load-example').onclick=()=>loadExample();
function download(body,name,type='application/json'){
  const url=URL.createObjectURL(body instanceof Blob?body:new Blob([body],{type}));const link=document.createElement('a');link.href=url;link.download=name;link.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
}
$('save-current').onclick=()=>download(encoder.encode(source),'current-lexis.yaml','application/yaml');
$('save-original').onclick=()=>opened&&download(opened.file,opened.name,'application/octet-stream');
$('save-rejected').onclick=()=>rejected&&download(rejected,rejected.name,'application/octet-stream');
$('save-findings').onclick=()=>findingsRaw&&download(findingsRaw,'lexis-stdout.txt','text/plain');
$('save-report').onclick=()=>rawReport&&download(rawReport,'lexis-workbench-report.json');
$('save-error').onclick=()=>errorRaw&&download(errorRaw,'lexis-stderr.txt','text/plain');
restart();loadExample(true);update();
