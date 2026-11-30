// Usage: node check_flow.cjs PLAYWRIGHT_MODULE BROWSER_EXECUTABLE
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require(process.argv[2]);
const assert = require('node:assert/strict');
(async()=>{
  const browser=await chromium.launch({executablePath:process.argv[3],headless:true});
  try {
    const page=await browser.newPage({viewport:{width:375,height:800}});
    const errors=[];page.on('pageerror',err=>errors.push(err.message));
    await page.goto(pathToFileURL(path.join(__dirname,'proof-context-flows.html')).href);
    const result=await page.evaluate(()=>{
      let cells=0,links=0;
      for(const mode of ['flow','pbs']){
        for(const scope of (mode==='flow'?['release','target_union']:['target_union'])){
          for(const measure of ['count','share']){
            for(const [name,value] of Object.entries({mode,scope,measure})){
              const ctl=document.getElementById(name);ctl.value=value;ctl.dispatchEvent(new Event('change'));
            }
            const d=JSON.parse(document.getElementById('data').textContent);
            const m=mode==='pbs'?d.pbs_by_context:d.flow[scope].matrix;
            for(let i=0;i<m.length;i++)for(let j=0;j<m[i].length;j++){
              const b=document.getElementById(`cell-${i}-${j}`);b.click();
              if(!document.getElementById('value').textContent.startsWith(m[i][j].toLocaleString('en-US')+' '))throw Error('Count mismatch');
              const anchors=[...document.querySelectorAll('#detailsrc a')];
              if(anchors.length!==(mode==='flow'&&m[i][j]>0?2:0))throw Error('Missing witness');
              if(anchors.length){const pair=d.flow[scope].witnesses[`${i+1},${j+1}`];anchors.forEach((a,n)=>{const [name,,line]=d.anchors[pair[n]];if(a.textContent!==name||!a.href.endsWith('#L'+line))throw Error('Source mismatch')});}
              links+=anchors.length;cells++;
            }
          }
        }
      }
      return {cells,links,noHorizontalPageOverflow:document.documentElement.scrollWidth<=window.innerWidth};
    });
    await page.locator('#cell-0-0').focus();await page.keyboard.press('ArrowRight');
    assert.equal(await page.locator('#cell-0-1').getAttribute('aria-pressed'),'true');
    assert.equal(result.cells,1184);assert.equal(result.noHorizontalPageOverflow,true);assert.deepEqual(errors,[]);
    console.log(JSON.stringify(result));
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
