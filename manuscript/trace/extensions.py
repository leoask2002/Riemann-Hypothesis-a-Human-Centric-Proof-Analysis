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
    records[k]=dict(**z,title=B[k]['name'] if k in R else A[k]['title'],locator=dates.get(k,a['locator']),url=a['url'],role=B[k]['argument'] if k in R else A[k]['role'])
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
