import init,{inspect_request} from "./pkg/lucia_history_inspector.js";
await init();
const probe=JSON.parse(inspect_request(JSON.stringify({
  operation:"compare",
  history_json:JSON.stringify({people_id:"synthetic-readiness",title:"Synthetic readiness",worldview:"Synthetic"}),
  profile_json:JSON.stringify({profile_id:"synthetic-readiness"}),
})));
if(probe.kind!=="report"||probe.comparison?.status!=="pass"){
  throw new Error("Rust comparison startup check failed.");
}
postMessage({type:"ready"});
self.onmessage=({data})=>{
  const started=performance.now();
  try{postMessage({type:"result",id:data.id,report:inspect_request(data.text),elapsedMs:performance.now()-started});}
  catch(error){postMessage({type:"error",id:data.id,message:String(error)});}
};
