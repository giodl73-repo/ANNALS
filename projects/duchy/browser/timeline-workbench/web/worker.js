import init,{evaluate} from './pkg/duchy_workbench.js';
try{await init();postMessage({type:'ready'});}catch(error){postMessage({type:'failure',message:'WASM startup failed: '+error.message});}
onmessage=({data})=>{if(data.type!=='evaluate')return;try{const raw=evaluate(data.request,data.sources,data.facts);postMessage({type:'result',raw});}catch(error){postMessage({type:'failure',message:'WASM evaluation failed: '+error.message});}};
