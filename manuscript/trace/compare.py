"""Rebuild an offline passage reader and the frozen-versus-rechecked cross-tab."""
from pathlib import Path
from collections import Counter
import json,html
D=Path(__file__).resolve().parent
def read(p):return json.loads((D/p).read_text(encoding='utf8'))
def h(s):return html.escape(str(s),quote=True)
M=read('../v2/methods/register.json')
T=read('passages.json')
grades={(a['id'],int(a['slot'])):a for a in T}
assert len(T)==len(grades)==116 and all(a['grade'] in ['W','C','T','U'] for a in T)
out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Earlier passages and transfer tests</title>
<style>body{max-width:59rem;margin:3rem auto;padding:0 1.4rem;color:#182f42;font:17px/1.53 Georgia,serif}h1,h2{line-height:1.18}h1{font-size:2.25rem}h2{font-size:1.45rem}section{border-top:2px solid #33716e;margin:2rem 0;break-inside:avoid}article{border-left:3px solid #9bbab5;padding-left:1rem;margin:1.5rem 0}a{color:#006368}nav{font:15px/1.9 system-ui}b,.state{font:600 .9rem/1.35 system-ui}.state{color:#93421e}summary{cursor:pointer}small{font:14px/1.4 system-ui} @media print{details{display:block}nav{display:none}}</style>
<h1 id="start">What the earlier arguments actually supply</h1>
<p>Read each producer, mathematical use and earlier passage before opening the assessment. The original slots are preserved. An additional passage is shown separately where required. A record can be corrected without changing any other row.</p>
<p><b>W</b> is the assembled operation in a comparable role. <b>C</b> identifies a substantive constituent. <b>T</b> identifies a quantitative trade-off. <b>U</b> means the cited passage has not established the comparison. None of the grades certifies the transfer of all hypotheses to a new setting.</p>
<nav>''']
out+=[' '.join('<a href="#%s">%s</a>'%(r['id'],r['id']) for r in M),'</nav>']
# These display corrections leave the original slots and the source-reuse counts intact.
argument_override = {
    'G31': 'Choose the length of a chain of differentiated theta lifts. The local multiplicity gain and global height cost must hold on that same chain as the spaces change. This comparison remains open. The final exponent calculation belongs to G35.'
}
passage_override = {
    ('G35', 2): ('Michel–Venkatesh, §§5.2.3–5.2.4, (5.12), pp. 98–99',
                  'https://arxiv.org/pdf/0903.3591#page=98')
}

counts=Counter()
for r in M:
    k=r['id']
    name=r['name'] if k!='G07' else 'Input forwarded twice. Original large-image label withdrawn'
    out.append(f'<section id="{k}"><h2>{k} &ensp;{h(name)}</h2><small><a href="{h(r["producer_source"])}">Input {r["prerequisite"]}</a> &rarr; <a href="{h(r["consumer_source"])}">Use {r["consumer"]}</a> &nbsp; · &nbsp; <a href="#start">Index</a></small><p>{h(argument_override.get(k,r["argument"]))}</p>')
    for item in r['comparisons']:
        s=item['slot'];x=grades[k,s]
        locator,url=passage_override.get((k,s),(item['locator'],item['url']))
        counts[x['grade']]+=1
        out.append(f'<article><b>Passage {s} &ensp;</b><a href="{h(url)}">{h(locator)}</a> &nbsp; <a href="{h(item["date_evidence_url"])}">{h(item["date"])}</a><p>{h(item["comparison"])}</p><details><summary>Inspect the reassessment</summary><p class="state">{h(x["grade"])} &nbsp; {h(x["preserved"])}</p><p><b>Transfer limit</b> &ensp;{h(x["missing"])}</p></details></article>')
    if k=='G50':out.append('<p><b>Replacement, excluded from the original count.</b> <a href="https://arxiv.org/pdf/1207.4709#page=11">Gan, Qiu and Takeda §2.6, Theorem 1.2</a> impose integer complementary ranks and dimension bounds with preserved parity. This supplies a constituent of the frame argument.</p>')
    if k=='G18':out.append('<p><b>Replacement, excluded from the original count.</b> <a href="https://arxiv.org/pdf/1409.6824#page=23">Gan and Ichino §6.4</a> identify the required local extension at a specified finite place when globalizing. The direction of construction is reversed. This supports the local identification as a constituent.</p>')
    if k=='A21':out.append('<p>In <a href="https://arxiv.org/pdf/1704.06103#page=3">Theorem 1(2) and Remark 2</a> the distinct-zero condition matters. The alternative at 1 is removed in the equal-residue case.</p>')
    if k in ['A04','A11','A14']:out.append('<p>Use <a href="https://arxiv.org/pdf/1512.03144v4">v4 of Mahatab and Mukhopadhyay</a>. For A04 see Theorem 2.1, for A11 and A14 see Assumptions 3.1 and the proof of Theorem 3.2. Theorem 3.4 has a different conclusion.</p>')
    out.append('</section>')
out.append('</html>')
(D/'comparisons.html').write_text('\n'.join(out),encoding='utf8')
print('Passage grades',counts)
for name,accept in [('whole','W'),('constituent','WC'),('broad','WCT')]:
    n=Counter(sum(grades[r['id'],s]['grade'] in accept for s in (1,2)) for r in M if r['id']!='G07')
    print(name, [n[i] for i in range(3)])

assert counts=={'W':37,'C':70,'T':5,'U':4}
assert {(k,s) for (k,s),v in grades.items() if v['grade']=='U'}=={('G07',1),('G07',2),('G18',2),('G50',2)}
for accept,expected in [('W',[28,21,8]),('WC',[2,3,52]),('WCT',[0,2,55])]:
    v=Counter(sum(grades[r['id'],s]['grade'] in accept for s in (1,2)) for r in M if r['id']!='G07')
    assert [v[i] for i in range(3)]==expected

worst=Counter(c['url'] for r in M for c in r['comparisons']).most_common(1)[0][0]
for repaired,want in [(False,50),(True,52)]:
    rows=[r for r in M if r['id']!='G07' and all(c['url']!=worst and (grades[r['id'],c['slot']]['grade']!='U' or repaired and r['id'] in ('G18','G50')) for c in r['comparisons'])]
    assert len(rows)==want

best=Counter((min((grades[r['id'],i]['grade'] for i in (1,2)),key='WCTU'.index),r['status']) for r in M)
assert best=={('W','derived'):28,('W','open'):1,('C','derived'):23,('C','open'):3,('T','derived'):1,('T','open'):1,('U','scope'):1}
