"""Freeze or verify complete original typed values twice, independently of adapter."""
import argparse,hashlib,json,subprocess
from pathlib import Path
B=Path(__file__).resolve().parent;p=argparse.ArgumentParser();p.add_argument('--binary',required=True,type=Path);p.add_argument('--freeze',action='store_true');a=p.parse_args()
def capture():
 result=subprocess.run([str(a.binary.resolve())],capture_output=True,check=True);assert not result.stderr
 data=result.stdout;offset=0;dataset=None;rows=[]
 while offset<len(data):
  end=data.index(b'\n',offset);header=data[offset:end].rstrip(b'\r');offset=end+1
  if header.startswith(b'DATASET '):dataset=header[8:].decode();continue
  label,size=header.rsplit(b' ',1);size=int(size);value=data[offset:offset+size].decode();offset+=size
  if data[offset:offset+2]==b'\r\n':offset+=2
  else:assert data[offset:offset+1]==b'\n';offset+=1
  parts=label.decode().split('|');op=parts[0];query={'operation':op}
  if op=='snapshot':query['year']=int(parts[1])
  if op in ['title','area']:query.update({('title_id'if op=='title'else'area_id'):parts[1],'year':int(parts[2])})
  if op in ['area_transfers','title_transfers']:query.update({('area_id'if op=='area_transfers'else'title_id'):parts[1],'rank':parts[2],'start':int(parts[3]),'end':int(parts[4])})
  rows.append({'label':str(len(rows))+' '+dataset+' '+label.decode(),'request':{'dataset':dataset,'query':query},'native_debug':value})
 return rows
rows=capture();assert rows==capture(),'Original values not deterministic'
path=B/'original-native-controls.json'
if a.freeze:
 assert not path.exists(),'Refuse to overwrite frozen values'
 path.write_text(json.dumps(rows,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
 record=B/'native-foundation.json';value=json.loads(record.read_text(encoding='utf-8'));value['frozen_native_sha256']=hashlib.sha256(path.read_bytes()).hexdigest();record.write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8',newline='\n')
else:assert rows==json.loads(path.read_text(encoding='utf-8'))
print(len(rows),'complete original native values match twice')
