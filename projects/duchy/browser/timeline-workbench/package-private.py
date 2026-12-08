"""Package clean Git blobs/modes, retained split grants and original dependency notices."""
import hashlib,html,json,shutil,subprocess,zipfile
from pathlib import Path
B=Path(__file__).resolve().parent;R=B.parents[1];P=R/'target/timeline-preview/DUCHY';S=R/'target/timeline-release/DUCHY'
def run(*args):return subprocess.check_output(list(map(str,args)),cwd=R)
def sha(b):return hashlib.sha256(b).hexdigest()
def write(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8',newline='\n')
def copy(p,q):assert p.is_file() and not p.is_symlink();q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
status=run('git','status','--porcelain').strip();assert not status,('Clean committed source required',status.decode())
run('python',B/'verify-foundation.py');head=run('git','rev-parse','HEAD').decode().strip()
preview=json.loads((P/'build.json').read_text(encoding='utf-8'));assert preview['commit']==head and not preview['dirty']
core=json.loads((B/'.cache/core-qualification.json').read_text(encoding='utf-8'));assert core['cases']==611 and core['memory_max_bytes']==67108864 and core['raw_stdio_refusals']==3
if S.exists():
    assert S.resolve().parent==R.resolve()/'target/timeline-release';shutil.rmtree(S)
S.mkdir(parents=True)
runtime=['index.html','style.css','app.js','worker.js','pkg/duchy_workbench.js','pkg/duchy_workbench_bg.wasm','pkg/package.json']
for name in runtime:
    if not name.startswith('pkg/'):assert (P/name).read_bytes()==run('git','show',head+':browser/timeline-workbench/web/'+name)
    copy(P/name,S/name)
assert sha((S/runtime[5]).read_bytes())==core['wasm_sha256']
packet=json.loads((P/'data/packet.json').read_text(encoding='utf-8'))
for name in ['sources','facts']:
    data=run('git','show',head+':fixtures/first-real.'+name)
    assert (P/'data'/('first-real.'+name)).read_bytes()==data
    assert sha(data)==packet[name]['sha256'] and len(data)==packet[name]['bytes']
assert packet['commit']==head and packet['graph_sha256']==sha((P/'data/parentage-graph-report.md').read_bytes())

for folder in ['data']:shutil.copytree(P/folder,S/folder)
# Independent data package, never represented as MIT runtime/software contents.
with zipfile.ZipFile(S/'reviewed-data.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
    archive.comment=head.encode()
    for path in sorted((S/'data').rglob('*')):
        if not path.is_file():continue
        info=zipfile.ZipInfo('DUCHY-reviewed-data/'+path.relative_to(S/'data').as_posix(),(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=int('100644',8)<<16;archive.writestr(info,path.read_bytes())

(S/'LICENSE').write_bytes(run('git','show',head+':LICENSE'))
for name in ['BUILD.md','SOURCE-SCOPE.md']:(S/name).write_bytes(run('git','show',head+':browser/timeline-workbench/'+name))
entries=[];source=[]
for entry in run('git','ls-tree','-rz','--full-tree',head).split(b'\0'):
    if not entry:continue
    info,name=entry.split(b'\t');mode,kind,oid=info.decode().split();assert kind=='blob' and mode in ['100644','100755'];entries.append((mode,oid,name.decode()))
batch=subprocess.run(['git','cat-file','--batch'],input=('\n'.join(x[1] for x in entries)+'\n').encode(),cwd=R,capture_output=True,check=True).stdout;offset=0
with zipfile.ZipFile(S/'source.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
    archive.comment=head.encode()
    def member(name,data,mode='100644'):
        info=zipfile.ZipInfo('DUCHY-source/'+name,(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=int(mode,8)<<16;archive.writestr(info,data)
    for mode,oid,name in entries:
        end=batch.index(b'\n',offset);header=batch[offset:end].split();size=int(header[2]);assert header[0].decode()==oid
        data=batch[end+1:end+1+size];offset=end+size+2;member(name,data,mode);source.append({'path':name,'mode':mode,'bytes':len(data),'sha256':sha(data)})
    assert offset==len(batch)
    member('.source-record.json',(json.dumps({'commit':head,'files':source},indent=2)+'\n').encode())
write(S/'source-files.json',source)
metadata=json.loads(run('cargo','+1.95.0','metadata','--manifest-path',B/'Cargo.toml','--locked','--format-version','1','--filter-platform','wasm32-unknown-unknown'))
native=json.loads(run('cargo','+1.95.0','metadata','--locked','--format-version','1'))
oracle=json.loads(run('cargo','+1.95.0','metadata','--manifest-path',B/'oracle/Cargo.toml','--locked','--format-version','1'))
packages=[]
for package in sorted({p['id']:p for p in metadata['packages']+native['packages']+oracle['packages']}.values(),key=lambda p:(p['name'],p['version'])):
    folder=Path(package['manifest_path']).parent;notices=[];records=[];first_party=not package.get('source')
    if first_party:
        # Preserve exact declarations alongside the retained original split grant notice.
        path=folder/'Cargo.toml';dest=S/'licenses/declarations'/(package['name']+'-Cargo.toml');dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(run('git','show',head+':'+path.relative_to(R).as_posix()));records.append({'path':dest.relative_to(S).as_posix(),'sha256':sha(dest.read_bytes()),'kind':'exact Cargo license declaration'})
    else:
        notices=[p for p in folder.iterdir() if p.is_file() and p.name.upper().startswith(('LICENSE','NOTICE','COPYRIGHT','UNLICENSE'))]
        if package.get('license_file'):notices.append(folder/package['license_file'])
        assert notices,('Missing original dependency notices',package['name'])
        for i,path in enumerate(sorted(set(notices))):
            dest=S/'licenses/dependencies'/(package['name']+'-'+package['version'])/(str(i)+'-'+path.name);copy(path,dest);records.append({'path':dest.relative_to(S).as_posix(),'sha256':sha(dest.read_bytes()),'kind':'original dependency notice'})
    packages.append({'name':package['name'],'version':package['version'],'source':package.get('source') or 'DUCHY tracked first-party source','license_metadata':package['license'],'first_party':first_party,'manifest':Path(package['manifest_path']).relative_to(R).as_posix() if first_party else None,'notices':records})
write(S/'dependencies.json',packages)
rust=Path(run('rustc','+1.95.0','--print','sysroot').decode().strip())/'share/doc/rust';copy(rust/'COPYRIGHT-library.html',S/'rust/COPYRIGHT-library.html');notices=[]
for path in sorted((rust/'licenses').rglob('*')):
    if path.is_file():dest=S/'rust/licenses'/path.relative_to(rust/'licenses');copy(path,dest);notices.append({'path':dest.relative_to(S).as_posix(),'sha256':sha(dest.read_bytes())})
assert notices;write(S/'rust/provenance.json',{'rustc':run('rustc','+1.95.0','-vV').decode().strip(),'copyright_sha256':sha((S/'rust/COPYRIGHT-library.html').read_bytes()),'notices':notices})
legal=['<h1>DUCHY licenses and notices</h1><p>Private source and artifacts. The original split license notice and prior grants are retained unchanged: software and ordinary software documentation use MIT; original non-software content uses CC BY-NC 4.0. Historical fixture data is separately scoped under source-specific rights in SOURCE-SCOPE.md. Neither MIT software nor CC BY-NC original content grants relicense third-party data. Dependencies and the Rust runtime retain their own notices. See SOURCE-SCOPE for access and authority.</p><p><a href="LICENSE">Original split license notice</a> · <a href="SOURCE-SCOPE.md">Source/access scope</a> · <a href="source-files.json">Exact source inventory</a> · <a href="dependencies.json">Cargo declarations</a> · <a href="rust/COPYRIGHT-library.html">Rust runtime notices</a> · <a href="rust/provenance.json">Runtime provenance</a></p>']
for p in packages:
    legal.append('<h2>'+html.escape(p['name']+' '+p['version'])+'</h2><p>'+html.escape(p['license_metadata'] or 'See notices')+'</p>')
    for n in p['notices']:legal.append('<p><a href="'+html.escape(n['path'])+'">'+html.escape(n['kind'])+'</a></p>')
(S/'licenses.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>DUCHY licenses and notices</title><body>'+''.join(legal)+'</body></html>',encoding='utf-8')
write(S/'build.json',{'schema':'duchy.timeline-workbench.v1','commit':head,'dirty':False,'repository':'https://github.com/giodl73-repo/DUCHY','full_git_archive':'https://github.com/giodl73-repo/DUCHY/archive/'+head+'.zip','source_files':len(source),'source_zip_sha256':sha((S/'source.zip').read_bytes()),'reviewed_data_zip_sha256':sha((S/'reviewed-data.zip').read_bytes()),'wasm_sha256':core['wasm_sha256'],'rustc':run('rustc','+1.95.0','-vV').decode().strip(),'wasm_bindgen':'0.2.127','native_tests':79,'raw_stdio_refusals':3,'original_typed_outputs':584,'complete_native_wasm_outcomes':611,'browser_cases':21,'runtime_files':runtime,'dependency_groups':len(packages),'rust_notice_files':len(notices),'memory_max_bytes':67108864,'core':core,'access':'Authenticated private Actions artifact; loopback serving only; no public deployment','scope':'Pinned DUCHY-owned reviewed packet and synthetic seed; original full native timeline answers. Stored source reviews are not fresh human approval. Graph validity does not imply complete hierarchy. No import/promotion or shared API grant.'})
files=[{'path':p.relative_to(S).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(S.rglob('*')) if p.is_file()]
runtime_bytes=sum((S/p).stat().st_size for p in runtime);total=sum(p['bytes']for p in files)
assert runtime_bytes<=1048576 and (S/'source.zip').stat().st_size<=33554432 and total<=67108864
write(S/'inventory.json',{'commit':head,'runtime_bytes':runtime_bytes,'bytes_excluding_inventory':total,'files':files})
print(json.dumps({'commit':head,'source_files':len(source),'files':len(files)+1,'runtime_bytes':runtime_bytes,'bytes':total,'dependencies':len(packages),'rust_notices':len(notices)}))
