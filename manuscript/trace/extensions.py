"""Recompute the historical populations and their overlap from the two inventories."""
from pathlib import Path
from collections import Counter
import json
D=Path(__file__).resolve().parent
def load(p):return json.loads((D/p).read_text(encoding='utf8'))
def unique(rows):
    z={x['id']:x for x in rows}
    assert len(z)==len(rows)
    return z
A=unique(load('../v2/ideas/catalogue.json'))
B=unique(load('../v2/route/rows.json')['rows'])
M=unique(load('../v2/methods/register.json'))
assert __debug__ and set(A)&set(B)==set(M) and len(M)==58
assert len(A)==255 and len(B)==100 and len(set(A)|set(B))==297
O={k for k,v in B.items() if v['kind']=='operation' and k!='G07'}
J={k for k,v in B.items() if v['kind']=='junction'}
R=O-set(A)
X=set(A)-set(B)
assert (len(O),len(J),len(R),len(X))==(65,34,8,197)
assert set.union(O,J,X,{'G07'})==set(A)|set(B)
assert all(len({s['url'] for s in v['sources'] if s['locator'] and s['comparison']})==2 and len(v['sources'])==2 for v in A.values())
assert len({s['url'] for v in A.values() for s in v['sources']})==365
assert Counter(v['verdict'] for v in A.values())=={'Pre-existent':194,'Earlier components':61}
assert Counter(k[0] for k in A)==dict(A=26,G=51,C=16,M=20,D=55,V=23,H=15,L=39,S=10)
result={'catalogue':len(A),'proof_register':len(B),'overlap':len(M),'all_ids':len(set(A)|set(B)),'proof_operations':sorted(O),'other_project_ids':sorted(X),'joins':sorted(J),'forwarded':['G07']}
print('Union 297 = 65 operations + 197 project entries + 34 joins + 1 wrapper')
(D/'populations.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')

w=unique(load('wider.json'))
assert set(w)==R|X and len(w)==205
p=load('passages.json')
original={k:min((u['grade'] for u in p if u['id']==k),key='WCTU'.index) for k in set(M)-{'G07'}}
assert Counter(original.values())=={'W':29,'C':26,'T':2}
assert Counter(w[k]['grade'] for k in X)=={'W':98,'C':99}
assert Counter(w[k]['grade'] for k in R)=={'W':3,'C':5}
for k,z in w.items():
    assert z['reason'] and z['limit'] and z['slot'] in (1,2)
proof=original|{k:w[k]['grade'] for k in R}
assert set(proof)==O and Counter(proof.values())=={'W':32,'C':31,'T':2}
print('Best displayed proof witnesses',Counter(proof.values()),'other project entries',Counter(w[k]['grade'] for k in X))

import re,html
guide=(D/'../v2/route/README.md').read_text(encoding='utf8')
pinned=load('sources.json')
assert set(pinned)==set(w)
def selected(k,i):
    if k in R:
        ln=next(t for t in guide.splitlines() if t.startswith('| '+k+' |'))
        pairs=re.findall(r'\[([^]]+)\]\((https?://[^ ]+?)\)(?=[\., ]|$)',ln)
    else:pairs=[(a['locator'],a['url']) for a in A[k]['sources']]
    if not 1<=i<=len(pairs):raise ValueError((k,i,'missing comparison'))
    loc,u=pairs[i-1]
    return dict(locator=loc,url=u,slot=i)
try:selected('R03',2)
except ValueError:pass
else:raise AssertionError('missing slot accepted')
plus=proof|{'G16':'W'}
assert {k for k in proof if proof[k]!=plus[k]}=={'G16'} and Counter(plus.values())=={'W':33,'C':30,'T':2}
def esc(s):
    t={'&':r'\&','§':r'\S{}','#':r'\#','%':r'\%','_':r'\_','’':"'",'–':'--','ℚ':r'\(\mathbb Q\)','√':r'\(\surd\)','ł':r'\l{}','ţ':r'\c{t}','ă':r'\u{a}','ś':r"\'{s}",'·':r'\textperiodcentered{}','$':r'\$','^':r'\textasciicircum{}','~':r'\textasciitilde{}'}
    return ''.join(t.get(c,c) for c in s)
def link(u,t):
    assert u.startswith(('http://','https://')) and not set(u)&set('{}\\\n')
    return r'\href{'+u.replace('%',r'\%').replace('#',r'\#').replace('&',r'\&').replace('~',r'\string~')+'}{'+t+'}'
dates={
'R01':'Atiyah and Macdonald (1969), Corollary 3.4(i), p. 39, finite sums of submodules',
'R02':'Goren (2001), p. 168, expansion before (4), manuscript p. 9',
'R03':'EGA I (1960), chapter 0, (3.1.2), (4.1.2), (5.4.7), pp. 23–24, 36, 51',
'R04':'Macías-Virgós et al. (2016), p. 1, classical transform before (1)',
'R05':'Jacobson (1945), §3, Lemma 2 and Theorem 6, pp. 232–233',
'R06':'Gan, Qiu and Takeda (2014), Propositions 7.2 and 11.2, preprint pp. 33, 53',
'R07':'H. J. S. Smith (1861), Art. 14, (67), p. 314, square matrices',
'R08':'Kisin (2009), (3.2.1) and Lemma (3.2.2), pp. 1153–1154'}
assert set(dates)==R

records={}
for k in sorted(R)+sorted(X):
    z=w[k];a=selected(k,z['slot'])
    assert a==pinned[k],(k,'changed selected passage')
    records[k]=dict(**z,title=B[k]['name'] if k in R else ('Use high-order zeros of an auxiliary function to bound a point count' if k=='G36' else A[k]['title']),locator=dates.get(k,a['locator']),url=a['url'],role=B[k]['argument'] if k in R else A[k]['role'])
(D/'witnesses.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
def entry(k):
    z=records[k]
    return (r'\hypertarget{wide-'+k+r'}{}\textbf{\color{ink}'+k+r'\quad '+esc(z['title'])+r'}\enspace{\color{clay}\textsf{\bfseries '+z['grade']+r'}}\par '+link(z['url'],esc(z['locator']))+r'\par '+esc(z['reason'])+r' \textit{Limit.} '+esc(z['limit'])+r'\par')
out=[r'\clearpage\begingroup\setlength{\parindent}{0pt}\raggedright\fontsize{9.5}{11.1}\selectfont']
for i in range(26):
    chunk=list(records)[i*205//26:(i+1)*205//26]
    if i==0:out+=[r'\subsection{Selected comparisons beyond the first 57 operations}\label{sec:wide}',r'R01--R08 extend the proof inventory. All other entries here describe the wider project. Each link opens the selected source. W marks a comparable whole use and C an earlier part. These are editorial readings. A link alone cannot date the version seen. The complete task descriptions appear in \texttt{witnesses.html}.\par\medskip']
    else:out+=[r'\clearpage{\sffamily\color{sea}\bfseries '+('Later operation and project entries' if 'R08' in chunk else 'Other project entries')+r'\hfill '+chunk[0]+' -- '+chunk[-1]+r'}\par\medskip']
    out+= [r'\vfill{\color{sea}\hrule height .25pt}\vfill '.join(entry(k) for k in chunk)]
out+=[r'\clearpage\endgroup']
(D/'wider.tex').write_text('\n'.join(out)+'\n',encoding='utf8')
h=html.escape
s=['<!doctype html><html lang="en"><meta charset="utf-8"><title>Additional comparisons</title><style>body{max-width:55rem;margin:4em auto;font:17px/1.48 Georgia;color:#173146}a{color:#005c63}article{border-bottom:1px solid #9ab5b4;padding:1em 0}h2{font:600 19px system-ui}</style><h1>Eight further proof operations and 197 project entries</h1><p>W denotes a whole use and C a constituent. Search by ID or phrase. The original 57 operations are in <a href="comparisons.html">the first register</a>. Source links identify passages. Date verification varies.</p>']
for k,z in records.items():
    s.append('<article id="'+k+'"><h2>'+k+' · '+h(z['title'])+' ('+z['grade']+')</h2><p>'+h(z['role'])+'</p><a href="'+h(z['url'])+'">'+h(z['locator'])+'</a><p>'+h(z['reason'])+' <i>Limit.</i> '+h(z['limit'])+'</p></article>')
(D/'witnesses.html').write_text('\n'.join(s)+'</html>\n',encoding='utf8')
print('Pinned 205 selected passages. Missing R03 slot rejected. G16 alone changes with the graph lemma.')

additional=plus|{'G35':'C'}
assert Counter(additional.values())=={'W':33,'C':31,'T':1}
for k in ['G31','G35']:
    assert [x['grade'] for x in p if x['id']==k]==['T','T']
(D/'grades.json').write_text(json.dumps({'fixed':proof,'graph':plus,'graph_and_scalar':additional},sort_keys=True,indent=2)+'\n',encoding='utf8')

from math import comb
from statistics import mean
groups=load('controls.json')['groups']
assert len(groups['ai'])==len(groups['human'])==150
def panel(g,r):
    rows=groups[g]
    triples=[v[r:r+3] for v in rows]
    assert all(len(x)==3 and min(x)>=0 and sum(x)>x[-1] for x in triples)
    sizes=[sum(x) for x in triples]
    hits=[a+b for a,b,c in triples]
    fixed=[comb(m,5)/comb(n,5) for m,n in zip(hits,sizes) if n>=5]
    return {'totals':list(map(sum,zip(*triples))),'pooled':sum(hits)/sum(sizes),'macro':mean(m/n for m,n in zip(hits,sizes)),'complete':sum(a==b for a,b in zip(hits,sizes)),'sample5':mean(fixed),'eligible':len(fixed),'max':max(sizes)}
results=[panel('ai',2),panel('human',2),panel('ai',5)]
assert [row['totals'] for row in results]==[[1017,611,880],[370,261,138],[1244,399,865]]
assert [row['complete'] for row in results]==[6,65,6]
assert [row['eligible'] for row in results]==[150,90,150]
assert [round(100*row['sample5'],2) for row in results]==[17.74,39.51,16.92]
assert [row['max'] for row in results]==[49,10,49]
assert sum(a[4]==a[7]==0 for a in groups['ai'])==3
assert all(sum(a[2:5])==sum(a[5:]) for a in groups['ai'])
assert sum(sum(a[2:5])>10 for a in groups['ai'])==113
def std(page):
    cells={}
    for g,rows in groups.items():
        for f,b,two,one,zero,*rest in rows:
            n=two+one+zero
            h=b if page else sum(n>t for t in (5,10,20))
            if h is None:continue
            cells.setdefault((f,h),{'ai':[],'human':[]})[g].append((two+one)/n)
    both=[(min(map(len,x.values())),x) for x in cells.values() if all(x.values())]
    mass=sum(t for t,x in both)
    return [len(both),mass]+[round(100*sum(t*mean(x[g])for t,x in both)/mass,2) for g in ('ai','human')]
assert std(True)==[10,12,69.85,82.29] and std(False)==[9,16,84.17,71.18]
(D/'cohorts.json').write_text(json.dumps(dict(results=results,pages=std(True),operations=std(False)),indent=2)+'\n',encoding='utf8')
print('300 proof records, fixed-size tests and common-support reversal verified.')

notes=load('junctions.json')
assert set(notes)==J and set(proof).isdisjoint(J)
assert {k for k in J if B[k]['status']=='open'}=={'J09','J12','J14','J16','J18','J20'}
assert {k for k in O if B[k]['status']=='open'}=={'G08','G13','G14','G17','G31'}
assert sum(B[k]['status']=='derived' for k in O)==60 and sum(B[k]['status']=='derived' for k in J)==28
assert len(A)+len(B)==355 and len(O|X)==262
def card(k):
    if k in M:return r'\opref{'+k+'}'
    if k in w:return r'\hyperlink{wide-'+k+r'}{\textsf{'+k+'}}'
    raise AssertionError(k)
def join(k):
    b=B[k];status=b['status'];j=k.replace('ζ',r'$\zeta$')
    chapter='11' if '-' in k else '08' if int(k[1:])<=9 else '09' if int(k[1:])<=20 else '10'
    ident=k.replace('ζ','zeta')
    links=', '.join(card(x) for x in b['linked_cards'])
    name=esc(b['name']).replace('ζ',r'$\zeta$')
    grade=r'\textcolor{clay}{OPEN}' if status=='open' else r'\textcolor{sea}{CONDITIONAL}'
    return r'\hypertarget{join-'+ident+r'}{}\textbf{\comp{route/chapters/'+chapter+'.md}{'+j+r'}\quad '+name+r'}\hfill{\sffamily\fontsize{8.1}{9}\selectfont '+grade+r'}\par '+notes[k]+r'\par{\small '+links+r'}\par'
out=[r'\clearpage\begingroup\raggedright\setlength{\parindent}{0pt}\fontsize{10.1}{11.8}\selectfont']
for i,(a,b) in enumerate([(0,8),(8,16),(16,25),(25,34)]):
    if not i:out+=[r'\subsection{Where the arguments must agree}\label{sec:interfaces}',r'The identifier links to the original argument and its formal locations. The labels below each explanation link to the operations. Conditional means that the inference follows with the stated inputs. An open entry specifies what remains to be proved in this reconstruction. The order is that of the register.\par\medskip']
    else:out+=[r'\clearpage{\sffamily\bfseries\color{sea}Compatibility of the inputs\hfill '+str(i+1)+r' of 4}\par\medskip']
    if i==3:out+=[r'\phantomsection\label{sec:lastjoin}']
    out+=[r'\vfill{\color{sea}\hrule height .25pt}\vfill '.join(join(k) for k in list(notes)[a:b])]
    if i==2:out+=[r'\smallskip\textit{G28 is a teaching example retained in the J20 cross-reference. It lies outside the proof denominator.}\par']
out+=[r'\clearpage\endgroup']
(D/'joins.tex').write_text('\n'.join(out)+'\n',encoding='utf8')
print('All 34 joins and reader cross-references resolved.')

# Finite independent check of the minimum span test (Corollary B.9).
from itertools import combinations
from math import gcd
def compare_orbits(n,length):
    values=range((n+4*length-1)//(4*length))
    actual=set()
    for start in range(n):
        for step in range(n):
            hits={(start+i*step)%n for i in range(length)}
            actual.update(combinations(sorted(x for x in hits if x in values),3))
    predicted={(u,v,z) for u,v,z in combinations(values,3) if (z-u)//gcd(v-u,z-v)<length}
    assert actual==predicted,(n,length,actual^predicted)
    return actual
found=compare_orbits(256,4)
assert len(found)==126 and (0,1,3) in found and (0,1,9) not in found
print('Orbit test passed. All 65,536 progressions give exactly the predicted 126 of 560 triples.')

# A retrospective cutoff applied to the unchanged 114 + 8 placements.
# Bibliographic years describe the recorded work, not necessarily every linked PDF version.
def placement(k,slot,grade,year,locator,url,preserved,limit,basis,date_url):
    return dict(id=k,slot=slot,title=B[k]['name'],grade=grade,year=int(year),
                locator=locator,url=url,transfer=preserved,limit=limit,
                date_basis=basis,date_url=date_url,application=B[k]['argument'],
                inputs=B[k]['left'],outputs=B[k]['right'])
pool=[]
for z in p:
    k,i=z['id'],z['slot']
    if k=='G07':continue
    a=M[k]['comparisons'][i-1]
    loc=a['locator']
    if k=='G35' and i==2:loc='Michel–Venkatesh, §§5.2.3–5.2.4, pp. 98–99'
    if k=='G24' and i==1:loc='Bernstein–Lapid, 2019 v1, §§1–2 and 5–6, especially pp. 16, 26–31. The numbering in the original atlas follows v3.'
    if k=='A16' and i==2:loc='Dirichlet, §§10–11, (16). Nonvanishing is used. The general real-character proof is omitted here.'
    pool.append(placement(k,i,z['grade'],a['date'][:4],loc,a['url'],z['preserved'],z['missing'],
                          a.get('date_basis','no explicit dating rationale') or 'no explicit dating rationale',a.get('date_evidence_url') or a['url']))
for k in sorted(R):
    a=records[k]
    pool.append(placement(k,a['slot'],a['grade'],re.search(r'\((\d{4})\)',dates[k])[1],dates[k],
                          a['url'],a['reason'],a['limit'],'year of cited work in R locator',a['url']))
assert len(pool)==len({(a['id'],a['slot']) for a in pool})==122
assert sum(a['grade']=='U' for a in pool)==2 and all(a['grade'] in ('W','C','T','U') for a in pool)
def matches(t=9999,rows=pool):
    best={}
    for a in sorted(rows,key=lambda a:('WCTU'.index(a['grade']),a['year'],a['slot'])):
        if a['year']<=t and a['grade']!='U':best.setdefault(a['id'],a)
    return dict(sorted(best.items()))
def summary16(t,rows=pool):
    h=matches(t,rows)
    return dict(**{g:sum(x['grade']==g for x in h.values()) for g in 'WCT'},
        missing=sorted(O-set(h)),qualifying_slots=sum(a['year']<=t and a['grade']!='U' for a in rows))
years={t:summary16(t) for t in (2010,2015,2018,2019,2021,9999)}
print('Fixed date tests',years)
assert [tuple(z[g] for g in 'WCT') for z in years.values()]==[(20,26,2),(28,32,2),(29,33,2),(30,33,2),(31,32,2),(32,31,2)]
assert {k:a['grade'] for k,a in matches().items()}==proof
dated=matches(2019)
assert set(dated)==O and {k for k,a in dated.items() if a['grade']!=proof[k]}=={'G27','G32'}
assert years[2018]['missing']==['G25']
version={'id':'G25','slot':2,'year':2018,'url':'https://arxiv.org/pdf/1804.07225v1#page=8',
         'locator':'Schembri, first preprint, pp. 8–9, finite trace comparison and Theorem 10'}
alternative=[a|version if (a['id'],a['slot'])==('G25',2) else a for a in pool]
assert set(matches(2018,alternative))==O
def base_url(a):return a['url'].split('#')[0]
deleted={u:sorted(O-set(matches(2019,[a for a in pool if base_url(a)!=u]))) for u in sorted({base_url(a) for a in pool if a['year']<=2019 and a['grade']!='U'})}
assert max(map(len,deleted.values()))==1
clean=[a for a in pool if not a['date_basis'].startswith('year in frozen bibliography')]
assert len(pool)-len(clean)==27
check={
 'A02':(2,1999,'https://websites.umich.edu/~lagarias/doc/bombieri.pdf'),
 'A15':(1,1999,'https://websites.umich.edu/~lagarias/doc/bombieri.pdf'),
 'A05':(1,2017,'https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf'),
 'A08':(2,2017,'https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf'),
 'A20':(2,2017,'https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf'),
 'A12':(2,2019,'https://arxiv.org/abs/1912.00853'),
 'A16':(2,2014,'https://arxiv.org/pdf/0808.1408#page=21')}
restored=clean.copy()
for k,(i,year,u) in check.items():
    a=next(a for a in pool if a['id']==k and a['slot']==i)
    assert a not in clean and year>=a['year']
    restored.append(a|dict(year=year,date_url=u,date_basis='additional check, translation date for A16'))
print('Year basis tests',summary16(9999,clean),summary16(2019,clean),summary16(2019,restored))
assert O-set(matches(rows=clean))==set(check)
results=dict(cutoffs={str(y) if y<9999 else 'all':s for y,s in years.items()},pool=pool,
             selected_2019=dated,one_url_omitted_2019=deleted,alternate_G25=version,
             alternate_2018=summary16(2018,alternative),withheld_all=summary16(9999,clean),
             withheld_2019=summary16(2019,clean),rechecked=restored[len(clean):],
             rechecked_2019=summary16(2019,restored))
e=html.escape
def detail(a):
    ld=lambda z: ', '.join(str(pair[0]) for pair in z)
    return (f'<article id="{a["id"]}"><small>{a["id"]} · {a["year"]} · {a["grade"]} · slot {a["slot"]}</small>'
        f'<h2>{e(a["title"])}</h2><p>{e(a["application"])}</p>'
        f'<p><b>Earlier text</b> <a href="{e(a["url"])}">{e(a["locator"])}</a></p>'
        f'<p><b>Preserved</b> {e(a["transfer"])}</p><p><b>Limit</b> {e(a["limit"])}</p>'
        f'<p>Declaration IDs {ld(a["inputs"])} → {ld(a["outputs"])} · <a href="{e(a["date_url"])}">Date evidence</a> · {e(a["date_basis"])}</p>'
        '<a href="#index">Back to index</a></article>')
page16="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Human mathematics by 2019 | 65 comparisons</title>
<style>body{max-width:48rem;margin:3rem auto;padding:0 1rem;font:18px/1.53 Georgia,serif;color:#15334a}
a,small,b{color:#00636b}small,nav{font:600 .93rem/1.9 system-ui}nav a{display:inline-block;margin-right:1rem}
article{border-top:1px solid #6f9c9b;padding:1.6rem 0;break-inside:avoid}h2{line-height:1.18;margin:.4rem 0}article:target{background:#f1faf9}
@media print{nav,article>a{display:none}}</style><main><h1 id="index">Human mathematics by 2019</h1>
<p>One comparison for each of 65 recorded operations. Follow the links to inspect the earlier passages. The index takes the strongest eligible grade, then the earliest recorded year and lowest slot number. W denotes a whole use (30), C a constituent (33), T a quantitative trade-off (2).</p>
<p>The cutoff applies to recorded works. A linked version may be later. Grades are editorial judgments. See chronology.json for all 122 placements, exclusions, date checks and alternatives. Declaration IDs refer to the route register.</p><nav>"""
page16+=''.join(f'<a href="#{k}">{k}</a>' for k in dated)+'</nav>'+''.join(map(detail,dated.values()))+'</main></html>'
print('Dated index',len(dated),'operations,',len(deleted),'URL groups,',sum(bool(s) for s in deleted.values()),'losses on single deletions.')

assert years[2019]['qualifying_slots']==112 and len(deleted)==91 and sum(bool(s) for s in deleted.values())==18
assert summary16(2019,clean)['missing']==sorted(check)
assert [summary16(2019,restored)[g] for g in 'WCT']==[29,34,2]
def grid_cell(k):
    z=dated[k]
    return (r'\hyperlink{'+('wide-' if k in R else 'atlas-')+k+r'}{\textsf{'+k+r'}}$_{'+str(z['slot'])+r'}$\, '+str(z['year'])+r'\,{\color{clay}\textsf{'+z['grade']+'}}')
keys16=list(dated)
grid16='\n'.join(' & '.join(grid_cell(k) for k in keys16[j::13])+r'\\[1pt]' for j in range(13))
(D/'dated-grid.tex').write_text(grid16+'\n',encoding='utf8')

# Distinguish links without a date_basis description from a bibliography-only basis.
full_basis=[a for a in pool if a['date_basis']!='no explicit dating rationale']
both=[a for a in clean if a['date_basis']!='no explicit dating rationale']
assert len(full_basis)==88 and len(matches(2019,full_basis))==52
assert len(both)==61 and len(matches(2019,both))==39
# Apply only to the 26 losses. This does not certify first invention or every linked version.
replacements={
 'A01':(1,1986,'https://secure.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1986.Kaczorowski_1.pdf','Journal facsimile, vol. 48, 173–185. Use the regular real boundary case.'),
 'A06':(2,2001,'https://uva.theopenscholar.com/ken-ono/publications/chebotarev-density-theorem-short-intervals-and-some-questions-serre','Author bibliography, J. Number Theory 91(2), 356–371.'),
 'A07':(1,2004,'https://people.math.ethz.ch/~kowalske/papers-books.html','Kowalski bibliography item 19. AMS book, not the web posting date.'),
 'A10':(2,2011,'https://www.impan.pl/en/publishing-house/journals-and-series/studia-mathematica/all/206/2/90907/integrated-version-of-the-post-8211-widder-inversion-formula-for-laplace-transforms','Studia Mathematica 206(2), 161–173.'),
 'A17':(2,2018,'https://arxiv.org/pdf/1805.05015v1#page=3','Inoue v1, p. 3, primitive inducer and Euler factors. The numbering in the register refers to the later journal article.'),
 'A21':(1,2014,'https://d-nb.info/1049238613/34#page=2','Ulm dissertation, doctoral date 18 March 2014.'),
 'G01':(2,2003,'https://ems.press/books/dms/250/4900','EMS Press, Kurihara chapter, 539–563.'),
 'G06':(1,1986,'https://www.numdam.org/item/ASENS_1986_4_19_2_231_0/','Hida, Ann. Sci. ENS 19(2), 231–273.'),
 'G10':(2,2014,'https://arxiv.org/abs/1003.4393','Qiu v3, 30 June 2014, p. 18.'),
 'G12':(1,2014,'https://arxiv.org/abs/1309.2373','Zhang v2, 6 March 2014.'),
 'G17':(2,2014,'https://arxiv.org/abs/1207.2936','Cascudo, Cramer and Xing v2, 28 April 2014.'),
 'G22':(2,2011,'https://arxiv.org/abs/0903.1409','Sun and Zhu v6, 25 January 2011.'),
 'G25':(2,2018,version['url'],version['locator']),
 'G34':(1,2017,'https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf#page=54','Thorner and Zaman, ANT 11, §9B.'),
 'G49':(2,2011,'https://authors.library.caltech.edu/records/jhnm6-zqs39','Flach, published December 2011, J. Reine Angew. Math. 661.'),
 'G13':(2,1971,'https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf#page=1','Gallagher, Acta Arithmetica 18, 77–81.'),
 'G14':(1,2007,'https://www.bernoulli.org/~bk/index.html','Kellner, Math. Comp. 76, 405–441. Corollary 7.3 also occurs in the 2005 revision of math/0409223.'),
 'G21':(1,1980,'https://www.numdam.org/item/CM_1980__41_2_207_0/','Casselman and Shalika, Compositio 41(2), 207–231, especially 213–215.'),
 'G31':(1,1983,'https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/42/3','Original 1982, 97–100. The correction at 42(3), 327, sets the conservative year.')}
extra=restored[len(clean):].copy()
for k,(i,year,u,why) in replacements.items():
    a=next(a for a in pool if a['id']==k and a['slot']==i)
    assert a not in both
    extra.append(a|dict(year=year,date_url=u,date_basis=why))
assert len(extra)==26 and {a['id'] for a in extra}==O-set(matches(2019,both))
reviewed=matches(2019,both+extra)
assert set(reviewed)==O
assert [summary16(2019,both+extra)[g] for g in 'WCT']==[29,34,2]
g24='https://arxiv.org/pdf/1911.02342v1#page=16'
notes={'G24':'Bernstein and Lapid v1 (2019), §§1–2 and 5–6, pp. 16, 26–31. The archived numbering follows v3 (2022).',
       'A17':replacements['A17'][3], 'G31':replacements['G31'][3]}
results.update(no_supplementary_basis=summary16(2019,full_basis),both_groups_excluded=summary16(2019,both),
               both_groups_repaired=summary16(2019,both+extra),targeted_26=sorted(extra,key=lambda a:a['id']),
               version_notes=notes,version_url_G24=g24,alternate_ledger=reviewed)
(D/'chronology.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
links16='<h2 id="versions">Dates and editions</h2><p>For G24 use <a href="'+g24+'">the first version</a>. '+notes['G24']+'</p>'
links16+='<p>Removing 34 placements with no explicit dating rationale leaves 52 matches by 2019. Removing the 27 bibliography-only placements as well leaves 39. Below are the 26 targeted date checks. Slots refer to this separate test, so they can differ from the main selection.</p>'
for a in results['targeted_26']:
    links16+=f'<p><b>{a["id"]} / {a["slot"]}</b> · <a href="{e(a["url"])}">{e(a["locator"])}</a> · <a href="{e(a["date_url"])}">{a["year"]}</a> · {e(a["date_basis"])}</p>'
page16=page16.replace('<nav>','<p><a href="#versions">Versions and the 26 date checks</a></p><nav>').replace('</main>',links16+'<a href="#index">Back to index</a></main>')
(D/'historical.html').write_text(page16,encoding='utf8')
