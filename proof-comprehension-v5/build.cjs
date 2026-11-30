/* Rebuild the standalone reader and its print edition with Node, marked,
 * Playwright and Chrome/Edge. --preview renders the available text in TEMP. */
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const {gunzipSync} = require("node:zlib");
const {pathToFileURL} = require("node:url");

const root = path.dirname(__dirname);
const names = ["introduction", "geometry", "analytic", "composition", "apparatus", "appendix", "plates", "geometric-proofs", "analytic-proofs", "formal-appendix", "bibliography"];
const meta = JSON.parse(fs.readFileSync(path.join(__dirname, "figures.json"), "utf8"));
const illustrationDir = path.join(root, "proof-comprehension-v3", "figures");
const renderingDir = path.join(root, "analysis", "roadmap_v3_tools");
const modules = process.env.READER_NODE_MODULES || path.resolve(path.dirname(process.execPath), "../node_modules");
const resolve = name => require.resolve(name, {paths: [modules, __dirname]});
const katex = require(path.join(renderingDir, "katex-0.16.22-katex.min.js"));
const {chromium} = require(resolve("playwright"));
const {PDFDocument, PDFName} = require(resolve("pdf-lib"));
const title = "Prime-sum windows and the critical line";
const subtitle = "A theorem-and-proof exposition of classical RH and Dirichlet GRH · Fifth edition";
const abstract = "For a fixed primitive character, the arithmetic construction bounds a weighted prime sum throughout arbitrarily late intervals. The analytic construction shows that an off-line zero would force larger moments of that same sum at the orders selected by those intervals. We prove the implications between these assertions, derive the five public conclusions of the Alpöge–Claude formal release, and give expanded arithmetic and analytic proofs. The PDF carries the cited project modules as a printed source appendix and the complete formal project and library sources as an electronic appendix. The prose uses named specialist results at the points identified in the text.";
const stem = "proof-comprehension-iteration-5";
const preview = process.argv.includes("--preview");
const fmt = value => String(value).replace(/[&<>"']/g, char =>
    ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"}[char]));
const read = location => fs.readFileSync(location, "utf8");

// Inline the stylesheet and licensed WOFF2 files from the pinned distribution.
// Reading tar headers in memory leaves the manuscript source tree unchanged.
function mathStyle() {
    const tar = gunzipSync(fs.readFileSync(path.join(renderingDir, "katex-0.16.22.tgz")));
    const entries = new Map();
    for (let offset = 0; offset + 512 <= tar.length && tar[offset];) {
        const header = tar.subarray(offset, offset + 512);
        const name = header.toString("utf8", 0, 100).split("\0")[0];
        const size = parseInt(header.toString("ascii", 124, 136).replace(/\0/g, "").trim(), 8);
        if (name.endsWith(".woff2") || name.endsWith("katex.min.css")) {
            entries.set(path.posix.basename(name), tar.subarray(offset + 512, offset + 512 + size));
        }
        offset += 512 + 512 * Math.ceil(size / 512);
    }
    return entries.get("katex.min.css").toString("utf8").replace(/src:([^}]*?)(?=[;}])/g, (value, sources) => {
        const target = sources.match(/url\((?:fonts\/)?([^)]*\.woff2)\)/);
        if (!target) throw Error("Unrecognized KaTeX font rule: " + value.slice(0, 100));
        const encoded = entries.get(target[1]).toString("base64");
        return 'src:url(data:font/woff2;base64,' + encoded + ') format("woff2")';
    });
}

const css = [
    ":root{color-scheme:light;--ink:#1b282a;--accent:#235d59;--rule:#bbc8c4;--muted:#465e5d;--paper:#fbfaf6;--sans:'Segoe UI',Arial,sans-serif}",
    "*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font:1.09rem/1.64 Cambria,Georgia,serif}",
    ".front,main{width:min(100% - 3rem,48rem);margin:0 auto}.front{padding:clamp(3rem,8vw,7rem) 0 2.6rem}.titleblock{border-top:4px solid var(--accent);padding-top:1.3rem}",
    ".titleblock h1{font-size:clamp(2.55rem,6.5vw,4.6rem);line-height:1.015;letter-spacing:-.045em;max-width:14em;font-weight:500;margin:0}.titleblock p{font-size:1.24rem;line-height:1.42;color:var(--muted);max-width:35em;margin:1.05rem 0 2.4rem}",
    ".contents{padding:1.1rem 0 1.2rem;border-block:1px solid var(--rule)}.contents h2,.fignum{font:600 .76rem/1.4 var(--sans);color:var(--accent);letter-spacing:.075em;text-transform:uppercase}.contents h2{margin:0 0 .7rem}",
    ".abstract{max-width:43rem;margin-bottom:1.8rem}.abstract p{margin:.55rem 0}.abstract .edition{font:.84rem/1.4 var(--sans);color:var(--muted)}",
    ".contents ol{column-count:2;column-gap:2rem;list-style:none;margin:0;padding:0}.contents li{break-inside:avoid;margin:0 0 .3rem;line-height:1.32}.contents a{font:500 .92rem/1.35 var(--sans);text-decoration:none}.toc-page{display:none}",
    "a{color:var(--accent);text-underline-offset:.16em;text-decoration-thickness:.06em;overflow-wrap:anywhere}a:hover,a:focus-visible{text-decoration:underline;color:#102e2d}article{margin:2rem 0 4.6rem;scroll-margin-top:2rem}",
    "h1,h2,h3,h4{line-height:1.2;color:#172e30}article h1{font-weight:500;font-size:clamp(1.9rem,4.4vw,2.8rem);letter-spacing:-.029em;border-top:2px solid var(--accent);padding-top:1rem;margin:0 0 1.25rem}",
    "article h2{font-size:1.46rem;font-weight:600;margin:1.8rem 0 .58rem}article h3{font-size:1.14rem;margin:1.24rem 0 .4rem}p{margin:.65em 0}ul,ol{padding-inline-start:1.45em}li{margin:.28em 0}strong{font-weight:700}",
    "blockquote{margin:1em 0;padding:.1rem 0 .1rem 1.2rem;border-left:3px solid var(--rule);color:var(--muted)}code{font:.88em/1.4 Consolas,monospace;overflow-wrap:anywhere}pre{white-space:pre-wrap}",
    ".katex{font-size:1.08em}.equation{text-align:center;overflow-x:auto;overflow-y:hidden;margin:.8rem 0;padding:.2rem 0;scrollbar-width:thin}.equation .katex-display{margin:0}",
    "table{border-collapse:collapse;margin:1rem 0;width:100%;font:.9em/1.41 var(--sans)}td,th{border-bottom:1px solid var(--rule);padding:.43em .5em;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{color:var(--accent);font-weight:650}",
    ".figure{margin:1.55rem 0;padding:1.05rem 0 .85rem;border-block:1px solid var(--rule);break-inside:avoid}.plate{text-align:center}.plate button{max-width:100%;display:inline-block;padding:0;background:transparent;border:0;cursor:zoom-in}.plate svg{display:block;width:auto;height:auto;max-width:100%;max-height:460px;margin:auto}",
    "figcaption{color:var(--muted);font:.92rem/1.47 var(--sans);margin:.5rem auto 0}.fignum{margin-right:.65em;white-space:nowrap}figcaption strong{color:#243d3c}figcaption strong::after{content:'.'}",
    ".tall{display:grid;grid-template-columns:minmax(155px,45%) 1fr;align-items:center;column-gap:1.5rem}.tall .plate svg{max-height:390px}.connections{font:.85rem/1.45 var(--sans);margin:.4rem 0 0;color:var(--muted);grid-column:1/-1}.connections summary{cursor:pointer}",
    "dialog{width:min(94vw,1400px);border:1px solid var(--rule);background:white;color:var(--ink);padding:1rem 1.2rem;max-height:96vh}dialog::backdrop{background:#122428aa}dialog div{display:flex;justify-content:space-between;align-items:center;gap:1rem;font-family:var(--sans)}dialog button{padding:.4rem .75rem;cursor:pointer}dialog section{max-height:76vh;overflow:auto;text-align:center}dialog img{max-width:none;height:auto}",
    ".workbench iframe{border:1px solid var(--rule);width:100%;height:890px;background:white}.static-bench{display:none}",
    "@media(max-width:650px){.front,main{width:calc(100% - 2rem)}.contents ol{column-count:1}.titleblock p{font-size:1.08rem}.tall{display:block}.tall .plate svg{max-height:355px}.workbench iframe{height:1000px}p,li{overflow-wrap:break-word}}",
    "@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}@page{size:A4;margin:18mm 21mm 19mm 22mm}",
    "@media print{*{-webkit-print-color-adjust:exact;print-color-adjust:exact}html{scroll-behavior:auto}body{background:white;color:#172526;font:10.7pt/1.43 Cambria,Georgia,serif}.front,main{width:auto;margin:0}.front{padding:6mm 0 1mm;break-after:page}",
    ".titleblock{border-top:3pt solid var(--accent);padding-top:6mm}.titleblock h1{font-size:36pt;max-width:13em;letter-spacing:-.04em}.titleblock p{margin:4mm 0 6mm;font-size:15pt;max-width:32em}.contents{padding:5mm 0}.contents h2{font-size:9pt;margin:0 0 4mm}.contents ol{column-count:1}.contents li{margin:1.2mm 0}.contents a{font:9.8pt/1.17 var(--sans)}",
    ".contents a{display:flex;align-items:baseline;gap:2mm}.contents a::after{content:'';flex:auto;order:1;border-bottom:.4pt dotted var(--rule)}.toc-page{display:block;order:2;min-width:1.5em;text-align:right;font-variant-numeric:tabular-nums}",
    ".abstract{margin:0 0 6.5mm;max-width:100%}.abstract p{margin:2mm 0}.abstract .edition{font:9pt/1.3 var(--sans)}",
    "article{margin:0;scroll-margin:0}article+article{break-before:page}article h1{font-size:24pt;padding-top:3mm;margin:0 0 6mm;line-height:1.12}article h2{font-size:15pt;margin:6mm 0 2mm}article h3{font-size:11.5pt;margin:4mm 0 1.3mm}h1,h2,h3,h4{break-after:avoid}p,li{widows:2;orphans:2}p{margin:2.1mm 0}li{margin:1mm 0}ol,ul{margin:2.4mm 0}a{color:#235954}table{font-size:8.3pt;margin:3mm 0}thead{display:table-header-group}tr{break-inside:avoid}",
    ".equation{overflow:visible;margin:3mm 0;padding:0;break-inside:avoid;font-size:var(--print-formula,inherit)}.figure{margin:4mm 0;padding:3mm 0;break-inside:avoid}.plate svg{max-height:95mm;max-width:100%}.tall{display:grid;grid-template-columns:42% 1fr;gap:4mm}.tall .plate svg{max-height:92mm}figcaption{font:9pt/1.33 var(--sans);margin:1.8mm 0 0}.fignum{font-size:7.7pt}.connections,dialog,.workbench iframe{display:none!important}.static-bench{display:block;border-left:2pt solid var(--rule);padding-left:4mm}.static-bench ol{margin-bottom:2mm}}",
    "@media print{#analytic-2,#analytic-proofs{line-height:1.35}#analytic-2 p,#analytic-proofs p{margin:1.6mm 0}#analytic-2 .figure{margin:2.4mm 0;padding:2mm 0}#analytic-2 .plate svg{max-height:81mm}#analytic-proofs .equation{margin:2.3mm 0}}",
    "@media print{#analytic-2 #figure-8 .plate button{width:102mm!important}#analytic-2 .equation{margin:2mm 0}#analytic-2 p:last-child{margin-bottom:0}}",
    "@media print{#apparatus-2 h2:nth-last-of-type(2){break-before:page}}",
].join("\n");

function asMath(tex, display) {
    const output = katex.renderToString(tex, {
        displayMode: display, output: "htmlAndMathml", throwOnError: true, strict: "ignore",
    });
    return display ? '<div class="equation" tabindex="0">' + output + '</div>' : output;
}

function renderFigure(file, figures) {
    const key = path.basename(file, ".svg");
    if (file !== key + ".svg" || !Object.hasOwn(meta, key)) throw Error("Unknown figure " + file);
    const [heading, description] = meta[key];
    const localFigure = path.join(__dirname, "figures", file);
    const svg = read(fs.existsSync(localFigure) ? localFigure : path.join(illustrationDir, file));
    const box = svg.match(/viewBox="([^"]+)"/)[1].trim().split(/\s+/).map(Number);
    const number = figures.length + 1;
    const anchor = "figure-" + number;
    figures.push({key, anchor, number});
    const ratio = box[2] / box[3];
    const cls = ratio < 0.70 ? "figure tall" : "figure";
    // Generated plates share local identifiers such as "clip". Bind their CSS,
    // markers and accessible labels to this occurrence before embedding the SVG.
    const ids = new Set(Array.from(svg.matchAll(/(?:^|\s)id="([^"]+)"/g), match => match[1]));
    const img = svg.replace(/(\sid=")([^"]+)/g, (_, start, id) => start + anchor + "-" + id)
        .replace(/#([\w-]+)/g, (original, id) => ids.has(id) ? "#" + anchor + "-" + id : original)
        .replace(/aria-labelledby="([^"]+)"/g, (_, labels) => 'aria-labelledby="' +
            labels.split(" ").map(id => anchor + "-" + id).join(" ") + '"');
    const desc = svg.match(/<desc[^>]*>([^<]*)<\/desc>/)?.[1] || "";
    const connections = desc && desc.includes("→") ?
        '<details class="connections"><summary>Read the connections</summary><p>' + desc + '</p></details>' : "";
    return '<figure id="' + anchor + '" class="' + cls + '"><div class="plate"><button type="button" ' +
        'style="width:min(' + box[2] + 'px, 100%)" ' +
        'class="enlarge" aria-label="Enlarge figure ' + number + '">' + img + '</button></div>' +
        '<figcaption><span class="fignum">Figure ' + number + '</span><strong>' + fmt(heading) +
        '</strong> ' + fmt(description) + '</figcaption>' + connections + '</figure>';
}

function workbench() {
    const document = read(path.join(illustrationDir, "change-a-condition.html"));
    return '<div class="workbench"><iframe title="Change a condition of the proof" sandbox="allow-scripts" srcdoc="' +
        fmt(document) + '"></iframe><div class="static-bench"><h3>Three parameter checks</h3><ol>' +
        '<li>At β = 0.54 and θ = 0.52, the exponent ½ + 9ε fits for ε = 0.001. With ε = 0.003 it exceeds θ.</li>' +
        '<li>At z = k<sup>u</sup> and x = kz, the exponent margin for the two cutoffs is u − 400. It changes sign between 399 and 401.</li>' +
        '<li>In the additive group modulo 8, averaging over {0,4} keeps the even character indices 0, 2, 4 and 6. ' +
        'Averaging over {0,2,4,6} keeps precisely 0 and 4.</li></ol>' +
        '<p>The standalone HTML edition includes the controls for all three experiments.</p></div></div>';
}

async function assemble(marked) {
    const headings = [], figures = [], sections = [];
    const usedAnchors = new Set(), pending = [];
    let mathCount = 0;
    for (const name of names) {
        const location = path.join(__dirname, name + ".md");
        if (!fs.existsSync(location)) { pending.push(name); continue; }
        const source = read(location).replace(/\r\n/g, "\n");
        // Shield equations from Markdown backslash and underscore processing.
        // The placeholders contain no Markdown punctuation and are restored after parsing.
        const replacements = [];
        const reserve = fragment => {
            const slot = "VFIVEFRAGMENT" + replacements.length + "END";
            replacements.push([slot, fragment]);
            return slot;
        };
        let protectedText = source.replace(/\\\[([\s\S]*?)\\\]|\$\$([\s\S]*?)\$\$/g,
            (_, bracket, dollar) => { mathCount++; return "\n\n" + reserve(asMath((bracket ?? dollar).trim(), true)) + "\n\n"; });
        protectedText = protectedText.replace(/\\\(([\s\S]*?)\\\)|(?<!\\)\$([^$\n]+?)(?<!\\)\$/g,
            (_, bracket, dollar) => { mathCount++; return reserve(asMath(bracket ?? dollar, false)); });
        protectedText = protectedText.replace(/^\{\{figure:([\w-]+\.svg)\}\}\s*$/gm,
            (_, file) => reserve(renderFigure(file, figures)));
        protectedText = protectedText.replace(/^\{\{workbench\}\}\s*$/gm, () => reserve(workbench()));
        let html = await marked.parse(protectedText, {gfm: true});
        for (const [slot, fragment] of replacements) {
            html = html.replace("<p>" + slot + "</p>", () => fragment).replaceAll(slot, () => fragment);
        }
        const parts = html.split(/(?=<h1>)/).filter(part => part.trim());
        if (parts.some(part => !part.startsWith("<h1>"))) throw Error("Each source must begin with a title: " + name);
        for (const [index, part] of parts.entries()) {
            const heading = part.match(/^<h1>([\s\S]+?)<\/h1>/)[1];
            let id = name + (index ? "-" + (index + 1) : "");
            if (usedAnchors.has(id)) throw Error("Duplicate chapter anchor " + id);
            usedAnchors.add(id);
            headings.push({id, heading});
            const body = part.replace(/^<h1>/, '<h1 class="chapter-heading">');
            sections.push('<article class="' + name + '" id="' + id + '">' + body + '</article>');
        }
    }
    if (pending.length && !preview) throw Error("Manuscript incomplete: " + pending.join(", "));
    if (!preview && new Set(figures.map(f => f.key)).size !== Object.keys(meta).length)
        throw Error("Full edition must include all captioned figures");
    const contents = '<nav aria-labelledby="contents-title" class="contents"><h2 id="contents-title">Contents</h2><ol>' +
        headings.map(h => '<li><a href="#' + h.id + '"><span>' + h.heading +
            '</span><span class="toc-page"></span></a></li>').join("") + '</ol></nav>';
    const header = '<header class="front"><div class="titleblock"><h1>' + fmt(title) + '</h1><p>' +
        fmt(subtitle) + '</p></div><div class="abstract"><p>' + fmt(abstract) +
        '</p><p class="edition"><a href="https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005">Formal release 40e56ba · Edition of 25 November 2026</a></p></div>' +
        contents + '</header>';
    const license = read(path.join(renderingDir, "katex-0.16.22-LICENSE")).replace(/-->/g, "");
    const script = 'const popup=document.querySelector("dialog");for(const button of document.querySelectorAll(".enlarge")){' +
        'button.addEventListener("click",()=>{const original=button.querySelector("svg");const image=popup.querySelector("img");' +
        'image.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(new XMLSerializer().serializeToString(original));' +
        'image.alt=original.querySelector("title").textContent;popup.querySelector("p").textContent=image.alt;popup.showModal()})}' +
        'popup.querySelector("button").onclick=()=>popup.close();';
    const html = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
        '<meta name="description" content="' + fmt(subtitle) + '"><title>' + fmt(title) + '</title><style>' +
        mathStyle() + css + '</style></head><body>' + header + '<main>' + sections.join("\n") +
        '</main><dialog aria-label="Enlarged figure"><div><p></p><button type="button">Close</button></div><section><img alt=""></section></dialog>' +
        '<script>' + script + '</script><!-- KaTeX license\n' + license + '\n--></body></html>';
    return {html, figures, headings, pending, mathCount};
}

async function verifyPage(page, result) {
    const failed = [];
    const expected = {figures: result.figures.length, chapters: result.headings.length, math: result.mathCount};
    await page.evaluate(() => document.fonts.ready);
    for (const width of [360, 1100]) {
        await page.setViewportSize({width, height: 850});
        failed.push(...await page.evaluate(counts => {
            const failures = [];
            for (const anchor of document.querySelectorAll('a[href^="#"]')) {
                if (!document.getElementById(decodeURIComponent(anchor.hash.slice(1)))) failures.push("Missing anchor " + anchor.hash);
            }
            for (const a of document.querySelectorAll("main a")) {
                const href = a.getAttribute("href");
                if (!/^(https?:\/\/|#|mailto:)/.test(href)) failures.push("Nonstandalone link " + href);
            }
            if (document.documentElement.scrollWidth > innerWidth + 2) failures.push("Page overflow at " + innerWidth);
            if (document.querySelectorAll("main article").length !== counts.chapters) failures.push("Chapter count");
            const plates = [...document.querySelectorAll("figure .plate svg")];
            if (plates.length !== counts.figures) failures.push("Figure count");
            for (const svg of plates) {
                if (!(svg.viewBox.baseVal.width > 0 && svg.getBoundingClientRect().width > 0)) failures.push("Empty SVG");
                for (const id of svg.getAttribute("aria-labelledby").split(" ")) {
                    if (!document.getElementById(id)) failures.push("Missing SVG description " + id);
                }
            }
            if (document.querySelectorAll("math").length !== counts.math) failures.push("Equation count");
            if (document.querySelector(".katex-error")) failures.push("Invalid TeX");
            if (/\{\{(?:figure:|workbench)|VFIVEFRAGMENT/.test(document.body.innerText)) failures.push("Unexpanded marker");
            return failures;
        }, expected));
    }
    if (result.figures.length) {
        await page.locator(".enlarge").first().click();
        if (!await page.locator("dialog").isVisible()) failed.push("Figure enlargement");
        await page.locator("dialog img").evaluate(image => image.decode());
        await page.keyboard.press("Escape");
    }
    if (await page.locator(".workbench iframe").count()) {
        const bench = page.frameLocator(".workbench iframe").first();
        await bench.locator("#power").fill("399");
        if (!(await bench.locator("#powers").innerText()).includes("exceeds")) failed.push("Cutoff control");
        await bench.locator("#order").selectOption("4");
        if (!(await bench.locator("#fourier").innerText()).includes("indices: none")) failed.push("Subgroup control");
        await bench.locator("#beta").fill("501");
        if (!(await bench.locator("#exponents").innerText()).includes("Reduce")) failed.push("Exponent control");
    }
    if (failed.length) throw Error([...new Set(failed)].join("\n"));
}

async function build() {
    const {marked} = await import(pathToFileURL(resolve("marked")).href);
    const result = await assemble(marked);
    const dir = preview ? path.join(os.tmpdir(), "rh-v5-render-preview") : path.join(__dirname, ".build", "reader");
    fs.mkdirSync(dir, {recursive: true});
    // Publishing waits for a successful render. Incomplete previews stay in TEMP.
    const work = fs.mkdtempSync(path.join(os.tmpdir(), "rh-v5-render-"));
    const htmlFile = path.join(work, stem + ".html"), pdfFile = path.join(work, stem + ".pdf");
    fs.writeFileSync(htmlFile, result.html);
    const executablePath = process.env.READER_BROWSER || [
        "C:/Program Files/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
    ].find(file => fs.existsSync(file));
    const browser = await chromium.launch({headless: true, executablePath});
    try {
        const context = await browser.newContext({offline: true});
        const page = await context.newPage();
        const loadProblems = [];
        page.on("pageerror", error => loadProblems.push(error.message));
        page.on("request", req => { if (/^https?:/.test(req.url())) loadProblems.push(req.url()); });
        await page.goto(pathToFileURL(htmlFile).href);
        await verifyPage(page, result);
        if (loadProblems.length) throw Error("Offline QA: " + loadProblems.join(", "));
        await page.emulateMedia({media: "print"});
        await page.setViewportSize({width: 627, height: 920});
        // Long formulas retain their TeX layout on paper and can scroll on a phone.
        await page.evaluate(() => {
            for (const eq of document.querySelectorAll(".equation")) {
                const body = eq.querySelector(".katex-html");
                const tag = eq.querySelector(".tag");
                const available = eq.clientWidth;
                const reserve = tag ? 2 * (tag.getBoundingClientRect().width + 8) : 0;
                const natural = [...body.children].filter(child => child !== tag).reduce((sum, child) => sum + child.getBoundingClientRect().width, 0);
                if (natural + reserve > available) {
                    eq.style.setProperty("--print-formula", Math.max(6, 10.7 * available / (natural + reserve) * 0.98) + "pt");
                }
            }
        });
        const options = {preferCSSPageSize: true, printBackground: true, tagged: true, outline: true,
            displayHeaderFooter: true, headerTemplate: "<span></span>",
            footerTemplate: '<div style="font:9px Arial;color:#4b615c;width:100%;text-align:center"><span class="pageNumber"></span></div>'};
        // The terminal page numbers depend on the browser's font metrics and
        // pagination. Resolve named links using the first print, then print again.
        const destinations = async bytes => {
            const document = await PDFDocument.load(bytes);
            const pages = new Map(document.getPages().map((item, index) => [String(item.ref), index + 1]));
            const dests = document.catalog.lookup(PDFName.of("Dests"));
            return result.headings.map(({id}) => {
                const dest = dests.lookup(PDFName.of(id));
                const index = pages.get(String(dest.get(0)));
                if (!index) throw Error("Missing PDF chapter target " + id);
                return index;
            });
        };
        const pages = await destinations(await page.pdf(options));
        await page.evaluate(numbers => {
            document.querySelectorAll(".toc-page").forEach((label, i) => label.textContent = numbers[i]);
        }, pages);
        const final = await page.pdf({...options, path: pdfFile});
        if (String(pages) !== String(await destinations(final))) throw Error("Contents pagination drifted");
        // Serialize only the intentional print metadata. Transient popup and
        // iframe state from the interaction tests do not enter the final HTML.
        const sizes = await page.locator(".equation").evaluateAll(items => items.map(item => item.style.getPropertyValue("--print-formula")));
        let tocIndex = 0, eqIndex = 0;
        const publish = result.html.replaceAll('<span class="toc-page"></span>', () =>
            '<span class="toc-page">' + pages[tocIndex++] + '</span>').replaceAll('<div class="equation" tabindex="0">', original => {
            const size = sizes[eqIndex++];
            return size ? '<div class="equation" style="--print-formula:' + size + '" tabindex="0">' : original;
        });
        fs.writeFileSync(htmlFile, publish);
        await context.close();
        for (const ext of ["html", "pdf"]) fs.copyFileSync(path.join(work, stem + "." + ext), path.join(dir, stem + "." + ext));
        console.log(JSON.stringify({output: dir, chapters: result.headings.length, figures: result.figures.length,
            math: result.mathCount, pending: result.pending}));
    } finally {
        await browser.close();
        for (const file of [htmlFile, pdfFile]) if (fs.existsSync(file)) fs.unlinkSync(file);
        fs.rmdirSync(work);
    }
}
build().catch(error => {console.error(error); process.exitCode = 1;});
