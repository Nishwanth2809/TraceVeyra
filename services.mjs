// Disposable loopback testbed. Fault labels stay on this side of the interface.
import http from 'node:http';
import {randomUUID} from 'node:crypto';
import {setTimeout as wait} from 'node:timers/promises';
import {once} from 'node:events';
import {readFileSync} from 'node:fs';
const cases=JSON.parse(readFileSync(0,'utf8'));
let current;
const servers=[];
async function listen(name, action){
  const server=http.createServer(async(req,res)=>{
    const start=performance.now();
    let status=200, log=null;
    try {
      await wait(5+Math.random()*12);
      if(current.target===name){
        await wait(165);
        status=503;
        log='Local operation exceeded its time budget';
      }else status=await action();
    } catch {status=502;log='Dependency unavailable';}
    current.spans.push({name,status,ms:+(performance.now()-start).toFixed(2),log});
    res.writeHead(status);res.end();
  });
  servers.push(server);
  server.listen(0,'127.0.0.1');await once(server,'listening');
  return 'http://127.0.0.1:'+server.address().port;
}
const payment=await listen('Payments',()=>{current.charges++;return 200});
const activate=await listen('Activation',()=>{current.access=true;return 200});
const checkout=await listen('Checkout',async()=>{
  for(const url of [payment,activate]){
    const r=await fetch(url,{headers:{'x-request-id':current.id},signal:AbortSignal.timeout(2500)});
    await r.text();
    if(!r.ok)return 502;
  }
  return 200;
});
const results=[];
for(const target of cases){
  current={target,id:randomUUID(),spans:[],charges:0,access:false};
  const r=await fetch(checkout,{signal:AbortSignal.timeout(6000)});
  await r.text();
  const {id,spans,charges,access}=current;
  // Remove child duration from the parent so waiting is not assigned twice.
  const parent=spans.at(-1);
  for(const s of spans)s.self=s.ms;
  parent.self=+Math.max(0,parent.ms-spans.slice(0,-1).reduce((a,s)=>a+s.ms,0)).toFixed(2);
  results.push({id,spans,charges,access});
}
servers.forEach(s=>{s.close();s.closeAllConnections()});
console.log(JSON.stringify(results));
