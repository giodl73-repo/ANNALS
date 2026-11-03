const fs=require('fs'),assert=require('assert');
const wasm=require('./.cache/node/duchy_workbench.js');
const packet=Object.fromEntries(['sources','facts'].map(n=>[n,fs.readFileSync('../../fixtures/first-real.'+n,'utf8').replace(/\r\n/g,'\n')]));
const rows=JSON.parse(fs.readFileSync('.cache/native-controls.json','utf8'));
for(const row of rows){const p=row.request.includes('"reviewed"')?{...packet}:{sources:'',facts:''};Object.assign(p,row.packet_override||{});assert.deepStrictEqual(JSON.parse(wasm.evaluate(row.request,p.sources,p.facts)),row.response,row.label);}
fs.writeFileSync('.cache/wasm-qualification.json',JSON.stringify({cases:rows.length,failures:[]}));console.log(rows.length+' complete native/WASM responses match');
