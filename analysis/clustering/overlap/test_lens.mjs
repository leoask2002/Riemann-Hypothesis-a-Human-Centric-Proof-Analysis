import {spawn} from 'node:child_process';
import {mkdtemp,readFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join,resolve,basename} from 'node:path';
import {pathToFileURL} from 'node:url';
import {setTimeout as delay} from 'node:timers/promises';

const temp=await mkdtemp(join(tmpdir(),'rh-overlap-lens-'));
const browser=spawn('C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
    ['--headless','--disable-gpu','--no-first-run','--remote-debugging-port=0','--user-data-dir='+temp,pathToFileURL(resolve(process.argv[2])).href],
    {stdio:'ignore',windowsHide:true});
let socket;
try {
    let session;
    for(let i=0;i<100;i++){
        try {
            const port=(await readFile(join(temp,'DevToolsActivePort'),'utf8')).split(/\r?\n/)[0];
            const targets=await(await fetch('http://127.0.0.1:'+port+'/json/list')).json();
            session=targets.find(t=>t.url.includes('proof-context-lens.html'));if(session)break;
        } catch {}
        await delay(140);
    }
    if(!session)throw new Error('Could not start local headless Edge');
    socket=new WebSocket(session.webSocketDebuggerUrl);
    await new Promise((res,rej)=>{socket.onopen=res;socket.onerror=rej});
    let next=0;const pending=new Map;
    socket.onmessage=({data})=>{const r=JSON.parse(data);if(r.id&&pending.has(r.id)){pending.get(r.id)(r);pending.delete(r.id)}};
    const req=(method,params={})=>new Promise(res=>{const id=++next;pending.set(id,res);socket.send(JSON.stringify({id,method,params}))});
    const expression=`(()=>{let cells=0;for(let i=0;i<dat.pairs.length;i++){const p=dat.pairs[i];by('pair').value=i;by('pair').dispatchEvent(new Event('change'));const all=[...document.querySelectorAll('.entries')];for(let j=0;j<3;j++){const anchors=[...all[j].querySelectorAll('a')];if(JSON.stringify(anchors.map(x=>x.textContent))!==JSON.stringify(p.groups[j].map(id=>dat.nodes[id][0])))throw Error('incorrect names');for(const x of anchors){if(!x.href.includes('40e56bab026552e089d7afcfeff08d2defb9c005'))throw Error('wrong source');cells++}}}by('filter').value='no_such_label';by('filter').dispatchEvent(new Event('input'));if(document.querySelectorAll('.entry').length)throw Error('filter');return {selections:dat.pairs.length,displayedEntries:cells,sourceNodes:Object.keys(dat.nodes).length}})()`;
    let run;
    for(let i=0;i<40;i++){
        run=await req('Runtime.evaluate',{expression,returnByValue:true});if(!run.result?.exceptionDetails)break;await delay(150);
    }
    if(run.result?.exceptionDetails)throw Error(JSON.stringify(run.result.exceptionDetails));
    console.log(JSON.stringify(run.result.result.value));
    await req('Browser.close');
} finally {
    socket?.close();browser.kill();
    if(resolve(temp).startsWith(resolve(tmpdir())+'\\') && basename(temp).startsWith('rh-overlap-lens-'))
        await rm(temp,{recursive:true,force:true,maxRetries:10,retryDelay:100}).catch(()=>{});
}
