"""Build the offline cluster profile and resolution explorer from the emitted tables."""
import csv
import json
import sys
from pathlib import Path


STYLE = """
:root{font:15px/1.48 system-ui,Arial,sans-serif;color:#152a30;background:#fafbf8;color-scheme:light}
*{box-sizing:border-box}body{max-width:920px;margin:0 auto;padding:18px}h2{font-size:1.15rem;margin:5px 0 12px}
label{display:inline-block;font-weight:600;margin:0 1rem .8rem 0}select{display:block;margin:.3rem 0 0;padding:.4rem;border:1px solid #8fa19f;border-radius:4px;background:white;color:inherit}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;margin:.6rem 0 1.1rem}th,td{border-bottom:1px solid #d5ded8;text-align:left;padding:.38rem .42rem;vertical-align:top}th{color:#204b4e}code{word-break:break-word}
.scroll{overflow:auto}.bar{display:block;width:clamp(45px,13vw,115px);height:.38rem;background:#e0e6df;position:relative}.bar i{display:block;height:100%;background:#358a80}tr.pick{background:#e1f1e9}a{color:#126873}p{margin:.35rem 0 .8rem}
"""


def rows(path):
    with path.open(encoding="utf-8",newline="") as f:
        return list(csv.DictReader(f))


def build(out):
    data={"profiles":rows(out/"cluster-profiles.csv"), "ward":rows(out/"ward-profiles.csv"),
          "curves":rows(out/"model-selection.csv"), "results":json.loads((out/"results.json").read_text(encoding="utf-8"))["results"]}
    template="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cluster profiles and resolution</title><style>STYLE_HERE</style>
<main><h2>Explore cluster profiles</h2><label>Clustering method<select id="model"><option value="context">Proof context · k-means</option><option value="ward">Proof context · Ward</option><option value="premises">Prerequisites only · k-means</option><option value="heat">Context and reuse · k-means</option></select></label><label>Cluster<select id="group"></select></label>
<div id="detail" aria-live="polite"></div><h2>Resolution diagnostics</h2><p id="explain"></p><div class="scroll"><table><thead><tr><th>Groups</th><th>Mean squared distance</th><th>Silhouette</th><th>Agreement of starts</th></tr></thead><tbody id="curve"></tbody></table></div></main>
<script type="application/json" id="data">DATA_HERE</script>
<script>
const D=JSON.parse(document.getElementById('data').textContent),model=document.getElementById('model'),group=document.getElementById('group');
const n=x=>Number(x).toLocaleString('en-US'),fmt=x=>Number(x).toFixed(3);
function el(tag,text){const e=document.createElement(tag);if(text!==undefined)e.textContent=text;return e}
function profile(){const m=model.value,isW=m==='ward',rows=isW?D.ward:D.profiles.filter(r=>r.method===m),r=rows.find(x=>(isW?x.ward_cluster:x.cluster)===group.value),detail=document.getElementById('detail');detail.replaceChildren();
let p=el('p');p.append(el('strong',n(r.size)+' declarations'),document.createTextNode(' · '+n(isW?r.in_cone:r.in_five_cone)+' in the five-target proof.'));detail.append(p);
let tb=el('table');for(let [key,v] of [['Leading prerequisite section',isW?r.main_prerequisite:r.main_prerequisite_section],['Leading consumer section',isW?r.main_consumer:r.main_consumer_section],['Leading source section',isW?r.main_source:r.main_source_section]]){if(v){let tr=el('tr');tr.append(el('th',key),el('td',v));tb.append(tr)}}detail.append(tb);
const file=isW?r.file:r.representative_file,line=isW?r.line:r.representative_line;let a=el('a',r.representative_name);a.href='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/'+file.split('/').map(encodeURIComponent).join('/')+'#L'+line;a.target='_blank';a.rel='noopener';p=el('p');p.append(document.createTextNode('Closest observed declaration to the cluster mean: '),a);detail.append(p)}
function change(){const m=model.value,w=m==='ward',k=D.results[m].k,rs=w?D.ward:D.profiles.filter(r=>r.method===m);group.replaceChildren();for(const r of rs){let o=el('option',w?r.ward_cluster:r.cluster);o.value=o.textContent;group.append(o)} profile();const curve=document.getElementById('curve');curve.replaceChildren();let ds=D.curves.filter(r=>r.method===(w?'context':m));document.getElementById('explain').textContent=w?'Ward is cut at the 16-group context elbow. The table below shows the k-means fit used to select that comparison scale.':'The highlighted row is the selected elbow. The three figures come from the tuning sample before the final whole-corpus fit.';for(const r of ds){const tr=el('tr');if(+r.k===k)tr.className='pick';let td=el('td',fmt(r.test_mean_squared_distance)),s=el('span'),i=el('i');s.className='bar';i.style.width=(100*r.test_mean_squared_distance/ds[0].test_mean_squared_distance)+'%';s.append(i);td.append(s);tr.append(el('th',r.k),td,el('td',fmt(r.silhouette)),el('td',fmt(r.start_agreement_ari)));curve.append(tr)}}
model.addEventListener('change',change);group.addEventListener('change',profile);change();
</script></html>"""
    (out/"cluster-explorer.html").write_text(template.replace("STYLE_HERE",STYLE).replace("DATA_HERE",json.dumps(data,ensure_ascii=False).replace("<","\\u003c")),encoding="utf-8")


if __name__=="__main__":
    build(Path(sys.argv[1]))
