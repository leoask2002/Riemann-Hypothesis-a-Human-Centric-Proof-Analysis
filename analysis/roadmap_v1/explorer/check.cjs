// node check.cjs PLAYWRIGHT_MODULE BROWSER_EXECUTABLE
const assert=require("node:assert/strict");
const {pathToFileURL}=require("node:url");
const path=require("node:path");
const {chromium}=require(process.argv[2]);
(async()=>{
 const browser=await chromium.launch({executablePath:process.argv[3],headless:true});
 try{
  const page=await browser.newPage({viewport:{width:390,height:840}});
  const errors=[];page.on("pageerror",e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.join(__dirname,"proof-roadmap.html")).href);
  const qa=await page.evaluate(()=>{
   const d=JSON.parse(document.getElementById("dataset").textContent),el=id=>document.getElementById(id),fmt=x=>x.toLocaleString("en-US",{maximumFractionDigits:2});
   const select=(id,value)=>{el(id).value=value;el(id).dispatchEvent(new Event("change"))};
   const check=(ok,why)=>{if(!ok)throw Error(why)};
   check(el("route-summary").textContent.startsWith("6 verified"),"Start view");
   let paths=0,missing=0,links=0,fields=0,cells=0,navigations=0;
   for(const p of d.paths){
    select("target",p.target);select("pillar",p.pillar);
    for(const direction of ["forward","back"]){
     select("direction",direction);const ids=p.edges.length?[p.edges[0][0],...p.edges.map(e=>e[1])]:[];if(direction==="back")ids.reverse();
     const actual=[...el("route-list").querySelectorAll("button")].map(x=>+x.dataset.id);
     check(JSON.stringify(actual)===JSON.stringify(ids),"Order mismatch");
     if(!ids.length){check(el("route-summary").textContent.includes("No directed path"),"Missing unreachable label");missing++}
     for(const id of ids){
      el("route-list").querySelector('[data-id="'+id+'"]').click();
      const n=d.nodes[id],a=el("route-detail").querySelector("a");
      check(el("route-detail").textContent.includes(n.name)&&a.href.endsWith("#L"+n.line),"Bad route source");links++;
     }paths++;
    }
   }
   el("tab-flow").click();check(!el("flow").hidden&&el("route").hidden,"Flow tab");
   for(const scope of Object.keys(d.flow)){select("flow-scope",scope);for(let i=0;i<16;i++){
    select("from",String(i+1));for(let j=0;j<16;j++){
     el("flow-list").querySelector('[data-context="'+(j+1)+'"]').click();
     const f=d.flow[scope],c=f.matrix[i][j];check(el("flow-detail").querySelector("p").textContent.startsWith(fmt(c)+" references"),"Flow value");
     const anchors=[...el("flow-detail").querySelectorAll("a")];check(anchors.length===(c?2:0),"Missing witness");
     if(c)f.witnesses[(i+1)+","+(j+1)].forEach((id,k)=>check(anchors[k].textContent===d.anchors[id][0],"Wrong witness"));cells++;
    }
   }}
   el("tab-field").click();for(const [scope,map] of Object.entries(d.fields)){select("field-scope",scope);for(const field of Object.keys(map)){
    [...el("field-list").querySelectorAll("button")].find(b=>b.dataset.field===field).click();const dd=el("field-detail");
    check(dd.querySelector("h2").textContent===field&&dd.querySelector("p").textContent.startsWith(fmt(map[field])+" fractional"),"Bad field");
    const btn=dd.querySelector("button");if(btn){const name=btn.title;btn.click();check(!el("route").hidden&&el("route-detail").textContent.includes(name),"Field to route failed");el("tab-field").click();navigations++}fields++;
   }}
   select("target",d.paths[0].target);select("pillar",d.paths.find(x=>x.pillar.includes("every_character_of_theta_integrals_local_matching")).pillar);select("direction","back");el("tab-route").click();
   const b=el("route-detail").querySelector(".buttons button");b.click();check(!el("flow").hidden,"Route to cluster failed");el("tab-route").click();
   for(const mode of ["route","flow","field"]){el("tab-"+mode).click();check(document.documentElement.scrollWidth<=window.innerWidth,"Mobile overflow in "+mode)}
   el("tab-route").click();return {paths,missing,links,cells,fields,navigations};
  });
  assert.equal(qa.paths,170);assert.equal(qa.missing,28);assert.equal(qa.cells,512);assert.equal(qa.fields,114);assert.deepEqual(errors,[]);
  await page.setViewportSize({width:1080,height:850});
  await page.screenshot({path:path.join(require("node:os").tmpdir(),"proof-roadmap-v1-desktop.png")});
  await page.setViewportSize({width:390,height:840});
  await page.screenshot({path:path.join(require("node:os").tmpdir(),"proof-roadmap-v1-mobile.png")});
  console.log(JSON.stringify(qa));console.log(require("node:os").tmpdir());
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
