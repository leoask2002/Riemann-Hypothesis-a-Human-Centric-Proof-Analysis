/* Build with Node, Playwright, marked, Mermaid 10.9.3 and KaTeX 0.16.22.
 * Optional overrides: READER_NODE_MODULES, READER_TOOLS_DIR, READER_BROWSER.
 * With --draft, build the available chapters while the rest are being written.
 */
const fs = require("node:fs");
const path = require("node:path");
const {createHash} = require("node:crypto");
const {pathToFileURL} = require("node:url");

const edition = path.resolve(__dirname, "..");
const workspace = path.dirname(edition);
const figureDir = path.join(edition, "figures");
const runtime = path.join(process.env.USERPROFILE || "", ".cache", "codex-runtimes",
    "codex-primary-runtime", "dependencies", "node", "node_modules");
const toolDir = process.env.READER_TOOLS_DIR || path.join(workspace, "analysis", "roadmap_v3_tools");
const modules = process.env.READER_NODE_MODULES || runtime;
const browserExe = process.env.READER_BROWSER ||
    ["C:/Program Files/Google/Chrome/Application/chrome.exe",
     "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"].find(p => fs.existsSync(p));
function renderingLibrary(name,version) {
    const filename=name+".min.js";
    const artifact=path.join(toolDir,name+"-"+version+"-"+filename);
    if (fs.existsSync(artifact)) return artifact;
    let folder=path.dirname(require.resolve(name,{paths:[modules,process.cwd()]}));
    while (folder!==path.dirname(folder)) {
        const manifest=path.join(folder,"package.json");
        if (fs.existsSync(manifest)) {
            const info=JSON.parse(fs.readFileSync(manifest,"utf8"));
            if (info.name===name && info.version===version) {
                const dist=path.join(folder,"dist",filename);
                if(fs.existsSync(dist))return dist;
            }
        }
        folder=path.dirname(folder);
    }
    throw new Error("Install "+name+"@"+version+" or supply the distribution via READER_TOOLS_DIR");
}
const mermaidJS = renderingLibrary("mermaid","10.9.3");
const katex = require(renderingLibrary("katex","0.16.22"));
const {chromium} = require(require.resolve("playwright", {paths:[modules, process.cwd()]}));
const utf8 = p => fs.readFileSync(p, "utf8");
const sha256 = data => createHash("sha256").update(data).digest("hex");
const escape = s => String(s).replace(/[&<>"']/g,c => ({"&":"&amp;","<":"&lt;",">":"&gt;","'":"&#39;",'"':"&quot;"}[c]));
const slug = p => path.basename(p,".md");
const fileName = path.join(workspace, "proof-comprehension-iteration-3.html");
const config = JSON.parse(utf8(path.join(__dirname,"pages.json")));
const draft = process.argv.includes("--draft");
const pages = Object.keys(config).filter(p => fs.existsSync(path.join(edition,p)));
const missing = Object.keys(config).filter(p => !pages.includes(p));
if (!draft && missing.length) throw new Error("Missing edition pages: "+missing.join(", "));

function writeStable(dest, value) {
    if (fs.existsSync(dest) && utf8(dest) === value) return;
    const temp = dest + "." + process.pid + ".tmp";
    fs.writeFileSync(temp, value);
    fs.renameSync(temp, dest);
}

function wrapped(label) {
    const lines = [];
    let line = "";
    for (const word of label.split(/\s+/)) {
        if (line && (line+" "+word).length>25) {
            lines.push(line);
            line = "";
        }
        line += (line?" ":"")+word;
    }
    return [...lines,line].join("<br/>");
}

function annotateGraph(code) {
    const labels = new Map([...code.matchAll(/\b(\w+)\["([^"]+)"\]/g)].map(m => [m[1],m[2]]));
    const edges = [];
    for (const line of code.split("\n")) {
        const match = line.trim().match(/^(\w+)(?:\["[^"]+"\])?\s*-->\s*(?:\|([^|]+)\|\s*)?(\w+)/);
        if (!match && line.includes("-->")) throw new Error("Unrecognized visual edge: " + line);
        if (match) {
            const [,a,condition,b] = match;
            if (!labels.has(a) || !labels.has(b)) throw Error("Unknown node: " + line);
            edges.push(labels.get(a) + (condition ? " ("+condition+")" : "") + " → " + labels.get(b));
        }
    }
    return {labels, edges};
}

async function graphAsset(page, code, basename, i, context) {
    const name = basename+"-"+i;
    const {labels,edges} = annotateGraph(code);
    const wrappedCode = code.replace(/\["([^"]+)"\]/g,(_,s) => '["'+wrapped(s)+'"]');
    const svg = await page.evaluate(async ({source,name,context,links})=>{
        const {svg} = await mermaid.render("graph-"+name, source);
        const doc = new DOMParser().parseFromString(svg, "image/svg+xml");
        if (doc.querySelector("parsererror")) throw Error("Invalid Mermaid SVG "+name);
        const root = doc.documentElement;
        const box=root.getAttribute("viewBox").split(/\s+/).map(Number);
        root.setAttribute("width",String(Math.ceil(box[2])));
        root.setAttribute("height",String(Math.ceil(box[3])));
        root.removeAttribute("style");
        const ns="http://www.w3.org/2000/svg";
        const title = doc.createElementNS(ns,"title");
        title.id="title-"+name;
        title.textContent=context;
        const desc=doc.createElementNS(ns,"desc");
        desc.id="desc-"+name;
        desc.textContent=links.join(". ");
        root.prepend(title,desc);
        root.setAttribute("role","img");
        root.setAttribute("aria-labelledby",title.id+" "+desc.id);
        const mounted=document.importNode(root,true);
        document.body.appendChild(mounted);
        try {
            for(const node of mounted.querySelectorAll("g.node")) {
                const box=node.querySelector("rect").getBoundingClientRect();
                const label=node.querySelector("text").getBoundingClientRect();
                if(label.left<box.left-1 || label.right>box.right+1 ||
                   label.top<box.top-1 || label.bottom>box.bottom+1) {
                    throw Error("Clipped label in "+name+": "+node.textContent);
                }
            }
        } finally {mounted.remove();}
        return new XMLSerializer().serializeToString(root);
    },{source:wrappedCode,name,context,links:edges});
    writeStable(path.join(figureDir,name+".svg"),svg+"\n");
    return {svg,alt:context, edges, name, nodes:labels.size};
}

function imageWidget(svg,alt,name,edges=[]) {
    const data="data:image/svg+xml;base64,"+Buffer.from(svg).toString("base64");
    const viewBox=svg.match(/viewBox="([^"]+)"/);
    const intrinsic=viewBox?Number(viewBox[1].trim().split(/\s+/)[2]):500;
    const trans=edges.length?'<details class="connections"><summary>Read the connections in words</summary><ol>'+
        edges.map(e=>"<li>"+escape(e)+"</li>").join("")+"</ol></details>":"";
    return '<figure id="figure-'+escape(name)+'" data-intrinsic="'+intrinsic+'"><div class="graphic"><img src="'+data+'" alt="'+escape(alt)+
        '" decoding="async" loading="lazy"></div><figcaption><button type="button" class="zoom" aria-label="Enlarge '+escape(alt)+
        '">Enlarge figure</button></figcaption>'+trans+'</figure>';
}

async function section(source, diagrams, marked, stats) {
    const filename=path.join(edition,source);
    let md=utf8(filename).replace(/\r\n/g,"\n");
    const widgets=[];
    const token=(value,block=false)=>{
        const id=widgets.push(value)-1;
        return (block?"\n\n":"")+"VTHREEWIDGET"+id+"END"+(block?"\n\n":"");
    };
    const fences=[...md.matchAll(/^\x60{3}mermaid\s*\n([\s\S]*?)^\x60{3}\s*$/gm)];
    const graphSources=new Map();
    for (const [i,m] of fences.entries()) {
        const preceding=md.slice(0,m.index);
        const heading=[...preceding.matchAll(/^#{1,3}\s+(.+)$/gm)].at(-1)[1];
        const d=await graphAsset(diagrams,m[1],slug(source),i+1,heading);
        stats.graphs.push({name:d.name,nodes:d.nodes,edges:d.edges.length});
        graphSources.set(m[0],token(imageWidget(d.svg,d.alt,d.name,d.edges),true));
    }
    for (const [pattern,value] of graphSources) md=md.replace(pattern,value);
    md=md.replace(/!\[([^\]]+)\]\(([^)\s]+\.svg)\)/g,(_,alt,url)=>{
        const asset=path.resolve(path.dirname(filename),url);
        const name=path.basename(asset,".svg");
        stats.plots.push(name);
        return token(imageWidget(utf8(asset),alt,name),true);
    });
    const exerciseHref="../figures/change-a-condition.html";
    if (md.includes("]("+exerciseHref+")")) {
        const exercise=path.resolve(path.dirname(filename),exerciseHref);
        md=md.replaceAll("]("+exerciseHref+")","](#change-a-condition)");
        md+="\n\n"+token('<section id="change-a-condition"><iframe title="Change a condition of the proof" '+
            'style="width:100%;height:min(82vh,52rem);border:1px solid #c8d6cf;border-radius:.4rem;" '+
            'sandbox="allow-scripts" srcdoc="'+escape(utf8(exercise))+'"></iframe></section>',true);
        stats.experiments++;
    }
    // Protect math from Markdown's emphasis and table-pipe processing.
    md=md.replace(/\x60{3}[\s\S]*?\x60{3}|\x60[^\x60\n]+\x60|\$\$([\s\S]*?)\$\$|\$([^\$\n]+)\$/g,(raw,display,inline)=>{
        if (raw.startsWith("\x60")) return raw;
        const isDisplay=display!==undefined;
        const expression=(isDisplay?display:inline).trim();
        let output;
        try {
            output=katex.renderToString(expression,{output:"mathml",displayMode:isDisplay,
                throwOnError:true,trust:false,strict:"ignore"});
        } catch (error) { throw new Error(source+" math '"+expression+"': "+error.message); }
        stats.math++;
        return token(isDisplay?'<div class="equation" tabindex="0" aria-label="Displayed equation">'+output+"</div>":output,isDisplay);
    });
    let html=marked.parse(md,{gfm:true});
    html=html.replace(/<p>\s*(VTHREEWIDGET\d+END)\s*<\/p>/g,"$1")
        .replace(/VTHREEWIDGET(\d+)END/g,(_,n)=>widgets[+n])
        .replace(/<table>/g,'<div class="table-wrap" tabindex="0" aria-label="Table"><table>')
        .replace(/<\/table>/g,"</table></div>");
    html=html.replace(/href="([^"]+)"/g,(original,url)=>{
        const native=url.match(/^https:\/\/app\.notion\.com\/p\/([\da-f]{32})/);
        const nativeTarget=native&&pages.find(p=>config[p].id.replaceAll("-","")===native[1]);
        if (nativeTarget) return 'href="#'+slug(nativeTarget)+'"';
        if (/^(https?:|#|mailto:)/.test(url)) return original;
        const rel=path.relative(edition,path.resolve(path.dirname(filename),url)).split(path.sep).join("/");
        if (pages.includes(rel)) return 'href="#'+slug(rel)+'"';
        if (fs.existsSync(path.resolve(path.dirname(filename),url))) return 'href="'+escape(edition.split(path.sep).at(-1)+"/"+rel)+'"';
        throw new Error("Unresolved local link in "+source+": "+url);
    });
    return '<article id="'+slug(source)+'">'+html+'</article>';
}

const css=`
:root{color-scheme:light;--ink:#193632;--line:#c8d6cf;--link:#07584c;--paper:#fffefa}
*{box-sizing:border-box}html{scroll-behavior:auto}body{margin:0;background:#f7f7f0;color:var(--ink);font:17px/1.62 "Segoe UI",Arial,sans-serif}main,header{max-width:56rem;margin:0 auto}header{padding:2.2rem clamp(1rem,5vw,3rem) 1.2rem}header h1{font:normal clamp(2.1rem,5vw,3rem)/1.16 Georgia,serif;margin:0 0 .6rem}header p{margin:.3rem 0}nav{margin:1.1rem 0}nav ol{padding-left:1.7rem}nav li{padding:.12rem 0}article{padding:1.3rem clamp(1rem,5vw,3rem) 1.8rem;background:var(--paper);border-top:1px solid var(--line);min-width:0}
article h1{font:normal clamp(1.65rem,4vw,2.25rem)/1.2 Georgia,serif;margin:1rem 0}h2{font-size:clamp(1.2rem,3vw,1.55rem);line-height:1.25;margin:1.6rem 0 .6rem}p{margin:.75rem 0}a,button,summary{color:var(--link)}a{text-underline-offset:.18em;overflow-wrap:anywhere}button,summary{cursor:pointer}summary{font-weight:600}button{font:inherit}
:focus-visible{outline:3px solid #ac5815;outline-offset:3px}figure{margin:1.3rem 0;padding:.6rem;border:1px solid var(--line);border-radius:.5rem;background:#fff}figure .graphic{text-align:center}figure img{display:block;max-width:100%;height:auto;margin:0 auto}.zoom{border:0;border-radius:.22rem;background:#e3f1e9;padding:.32rem .6rem;font-size:.9rem}figcaption{margin:.38rem 0}.connections{padding:.3rem 0;font-size:.9rem}.connections li{margin:.28rem 0}.connections ol{padding-left:1.6rem}
.table-wrap,.equation{overflow-x:auto;max-width:100%;margin:1rem 0}.table-wrap{padding:.12rem}table{border-collapse:collapse;width:100%;font-size:.92rem}td,th{border:1px solid var(--line);vertical-align:top;padding:.4rem .55rem;text-align:left;min-width:6.5rem}th{background:#e9f1e9}.equation{padding:.45rem 0}.equation math{margin-inline:auto}math{font-family:"Cambria Math","STIX Two Math",math;font-size:1.06em}.katex-display{display:block}code{overflow-wrap:anywhere;font-size:.9em;background:#eef3ee}pre{max-width:100%;overflow:auto;padding:.6rem}article footer{margin-top:1.3rem;border-top:1px solid var(--line);padding-top:.65rem;font-size:.93rem}
dialog{max-width:95vw;max-height:94vh;padding:.85rem;border:1px solid var(--link);background:var(--paper)}dialog button{margin-bottom:.55rem}dialog .canvas{overflow:auto;max-height:76vh;max-width:88vw}dialog img{display:block;max-width:none}dialog::backdrop{background:rgba(17,36,32,.72)}@media print{body,article{background:white}header,main{max-width:none}article{border:0;padding:.3rem 0;break-before:page}nav,footer,.zoom,.connections,dialog{display:none!important}.graphic img{max-height:19cm}figure,.equation,th{break-inside:avoid}h1,h2,h3{break-after:avoid}a{color:inherit}table{font-size:9pt}body{font-size:11pt}.table-wrap,.equation{overflow:visible}}
`;
const controls=`
const dialog=document.getElementById("enlarged"),large=dialog.querySelector("img");
function setInitialReadingMode(){
 const mobile=matchMedia("(max-width: 610px)").matches;
 document.querySelectorAll("figure[data-intrinsic]").forEach(figure=>{
  const connections=figure.querySelector(".connections");
  if(connections)connections.open=mobile && 16*figure.clientWidth/Number(figure.dataset.intrinsic)<11.5;
 });
}
setInitialReadingMode();
matchMedia("(max-width: 610px)").addEventListener("change",setInitialReadingMode);
document.querySelectorAll("figure .zoom").forEach(button=>button.addEventListener("click",()=>{
 const image=button.closest("figure").querySelector("img");
 large.src=image.src;large.alt=image.alt;large.style.width=Math.max(500,image.naturalWidth)+"px";
 dialog.showModal();dialog.querySelector("button").focus();
}));
dialog.querySelector("button").addEventListener("click",()=>dialog.close());
dialog.addEventListener("close",()=>{large.removeAttribute("src");});
`;

async function build() {
    const {marked}=await import(pathToFileURL(require.resolve("marked",{paths:[modules,process.cwd()]})).href);
    const browser=await chromium.launch({headless:true,executablePath:browserExe});
    try {
        const rendering=await browser.newPage({viewport:{width:1200,height:1000}});
        await rendering.setContent("<!doctype html><html><head><meta charset='utf-8'></head><body></body></html>");
        await rendering.addScriptTag({path:mermaidJS});
        await rendering.evaluate(()=>mermaid.initialize({startOnLoad:false,securityLevel:"strict",
            deterministicIds:true,deterministicIDSeed:"v3-reader",theme:"base",
            flowchart:{htmlLabels:false,nodeSpacing:14,rankSpacing:28,diagramPadding:9,curve:"linear",padding:12},
            themeVariables:{fontFamily:"Arial, sans-serif",fontSize:"16px",primaryColor:"#e8f3eb",
                primaryBorderColor:"#3c7060",primaryTextColor:"#193632",lineColor:"#375b53",edgeLabelBackground:"#fffefa"}}));
        const stats={graphs:[],plots:[],math:0,experiments:0},sections=[];
        for (const p of pages) {
            let content=await section(p,rendering,marked,stats);
            const next=pages[sections.length+1];
            const footer='<footer><a href="#contents">Contents</a>'+
                (next?' · <a href="#'+slug(next)+'">Next · '+escape(config[next].title)+'</a>':"")+"</footer>";
            sections.push(content.replace("</article>",footer+"</article>"));
        }
        const links=pages.map(p=>'<li><a href="#'+slug(p)+'">'+escape(config[p].title)+'</a></li>').join("");
        const html='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Reading the Alpöge–Claude proof · visual edition</title><style>'+css+
            '</style></head><body><header id="contents"><h1>Reading the Alpöge–Claude proof</h1><p>Visual edition · classical RH and Dirichlet L-functions</p><nav aria-label="Contents"><details open><summary>Contents</summary><ol>'+links+
            '</ol></details></nav></header><main>'+sections.join("\n")+'</main><dialog id="enlarged" aria-label="Enlarged figure"><button type="button">Close figure</button><div class="canvas"><img alt=""></div></dialog><script>'+controls+'</script></body></html>';
        const candidate=fileName+"."+process.pid+".draft.html";
        writeStable(candidate,html);
        await rendering.close();
        try {
            await checkReader(browser,stats,candidate);
            writeStable(fileName,html);
            const receipt={
                includedPages:pages, pendingPages:missing,
                sourceSHA256:Object.fromEntries(pages.map(p=>[p,sha256(fs.readFileSync(path.join(edition,p)))])),
                htmlSHA256:sha256(html), htmlBytes:Buffer.byteLength(html),
                browser:browser.version(), offline:true, testedWidths:[320,390,1100],
                mermaidDiagrams:stats.graphs, quantitativeFigures:stats.plots,
                totalNodeLabelsChecked:stats.graphs.reduce((sum,graph)=>sum+graph.nodes,0),
                mathmlExpressions:stats.math,
                embeddedWorkbenches:stats.experiments,
                checks:["SVG node labels fit their boxes","all images decode offline",
                    "no external network requests","internal links resolve","chapter and math counts match",
                    "all images fit the viewport","page width fits each viewport",
                    "figure enlargement and Escape dismissal","print hides reader controls",
                    ...(stats.experiments?["offline embedded exponent, cutoff and subgroup experiments respond"]:[])]
            };
            writeStable(path.join(__dirname,"reader-qa.json"),JSON.stringify(receipt,null,2)+"\n");
        } finally {fs.rmSync(candidate,{force:true});}
        console.log(JSON.stringify({chapters:pages.length,missing,graphs:stats.graphs,plots:stats.plots,math:stats.math,bytes:Buffer.byteLength(html)}));
    } finally { await browser.close(); }
}

async function checkReader(browser,stats,candidate) {
    const context=await browser.newContext({offline:true});
    const page=await context.newPage();
    await page.setViewportSize({width:390,height:840});
    const errors=[];
    page.on("pageerror",err=>errors.push(err.message));
    page.on("request",req=>{if (/^https?:/.test(req.url())) errors.push("External request "+req.url());});
    await page.goto(pathToFileURL(candidate).href);
    await page.locator('figure img').evaluateAll(images=>Promise.all(images.map(img=>{img.loading="eager";return img.decode();})));
    for (const width of [320,390,1100]) {
        await page.setViewportSize({width,height:840});
        const failed=await page.evaluate(({math,figs,sections})=>{
            const f=[];
            if(document.documentElement.scrollWidth>innerWidth+1) f.push("page overflows at "+innerWidth);
            if(document.querySelectorAll("math").length!==math) f.push("math count");
            if(document.querySelectorAll("figure img").length!==figs) f.push("figure count");
            if(document.querySelectorAll("main article").length!==sections) f.push("chapter count");
            if(document.querySelector(".katex-error")) f.push("math parse error");
            for(const a of document.querySelectorAll('a[href^="#"]')) if(!document.getElementById(a.hash.slice(1))) f.push("broken link "+a.hash);
            for(const img of document.querySelectorAll("figure img")) if(!img.complete||!img.naturalWidth||img.getBoundingClientRect().width>innerWidth) f.push("figure size "+img.alt);
            return f;
        },{math:stats.math,figs:stats.graphs.length+stats.plots.length,sections:pages.length});
        errors.push(...failed);
    }
    const button=page.locator("button.zoom").first();
    await button.click();
    if (!await page.locator("dialog").isVisible()) errors.push("enlarge");
    await page.keyboard.press("Escape");
    if (await page.locator("dialog").isVisible()) errors.push("dismiss");
    if (stats.experiments) {
        const frame=page.frameLocator("#change-a-condition iframe");
        await frame.locator("#power").fill("399");
        if (!(await frame.locator("#powers").textContent()).includes("exceeds the allowance")) errors.push("cutoff exercise");
        await frame.locator("#order").selectOption("4");
        if (!(await frame.locator("#fourier").textContent()).includes("indices: none")) errors.push("subgroup exercise");
        await frame.locator("#beta").fill("501");
        if (!(await frame.locator("#exponents").textContent()).includes("Reduce")) errors.push("exponent exercise");
    }
    await page.emulateMedia({media:"print"});
    if (await button.isVisible()) errors.push("print controls");
    await context.close();
    if(errors.length)throw new Error(errors.join("\n"));
}
build().catch(err=>{console.error(err);process.exitCode=1});
