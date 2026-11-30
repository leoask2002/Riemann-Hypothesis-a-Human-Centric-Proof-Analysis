import {spawn} from "node:child_process";
import {mkdtemp,readFile,rm} from "node:fs/promises";
import {tmpdir} from "node:os";
import {join,resolve} from "node:path";
import {pathToFileURL} from "node:url";
const [file,browser]=process.argv.slice(2);
const profile=await mkdtemp(join(tmpdir(),"rh-stats-qa-"));
const child=spawn(browser,["--headless=new","--disable-gpu","--no-first-run","--no-default-browser-check",
  "--disable-background-networking","--remote-debugging-port=0","--user-data-dir="+profile,"about:blank"],
  {windowsHide:true,stdio:"ignore"});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let ws;
try{
  let port;
  for(let i=0;i<160;i++){try{port=(await readFile(join(profile,"DevToolsActivePort"),"utf8")).split(/\r?\n/)[0];break}catch{await sleep(125)}}
  if(!port)throw Error("DevTools did not start");
  const endpoints=await(await fetch("http://127.0.0.1:"+port+"/json/list")).json();
  ws=new WebSocket(endpoints.find(x=>x.type==="page").webSocketDebuggerUrl);
  await new Promise((res,rej)=>{ws.onopen=res;ws.onerror=rej});
  let id=0; const pending=new Map();
  ws.onmessage=event=>{const x=JSON.parse(event.data);if(x.id&&pending.has(x.id)){pending.get(x.id)(x);pending.delete(x.id)}};
  const send=(method,params={})=>new Promise((res,rej)=>{const key=++id;pending.set(key,x=>x.error?rej(Error(x.error.message)):res(x.result));ws.send(JSON.stringify({id:key,method,params}))});
  await send("Page.enable");await send("Page.navigate",{url:pathToFileURL(resolve(file)).href});
  for(let i=0;i<80;i++){const r=await send("Runtime.evaluate",{expression:"document.getElementById('group')?.options.length>0"});if(r.result.value)break;await sleep(100)}
  const t=await send("Runtime.evaluate",{returnByValue:true,expression:`(()=>{
    let checked=0;for(const mode of ['context','ward','premises','heat']){
      const target=mode==='ward'?D.ward:D.profiles.filter(q=>q.method===mode);
      model.value=mode;model.dispatchEvent(new Event('change'));
      if(group.options.length!==target.length||document.querySelectorAll('#curve tr').length!==8)throw Error('model');
      for(const r of target){
        group.value=mode==='ward'?r.ward_cluster:r.cluster;group.dispatchEvent(new Event('change'));
        const d=document.getElementById('detail'),a=d.querySelector('a');
        if(!d.innerText.includes(Number(r.size).toLocaleString('en-US'))||a.textContent!==r.representative_name||
          !a.href.endsWith('#L'+(mode==='ward'?r.line:r.representative_line)))throw Error(mode+' '+group.value);
        checked++;
      }
    }return {profiles:checked,models:4,source_links:checked}})()`});
  if(t.result.value?.profiles!==60)throw Error(JSON.stringify(t.exceptionDetails??t.result));
  console.log(JSON.stringify(t.result.value));
  await send("Browser.close").catch(()=>{});
}finally{ws?.close();child.kill();await sleep(250);await rm(profile,{recursive:true,force:true,maxRetries:2}).catch(()=>{})}
