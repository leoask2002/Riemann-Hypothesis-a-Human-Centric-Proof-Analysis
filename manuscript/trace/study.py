"""Run the paper's computations with standard Python 3.11+. Use assertions."""
from pathlib import Path
from collections import Counter
import json, math
D=Path(__file__).resolve().parent
def read(s):return json.loads((D.parent/'v2'/s).read_text(encoding='utf8'))
M=read('methods/register.json')
R=read('route/rows.json')['rows']
I=read('ideas/catalogue.json')
ids={r['id'] for r in M}
assert __debug__ and len(M)==len(ids)==58
assert ids=={f'A{i:02}' for i in range(1,22)}|{f'G{i:02}' for i in (*range(1,28),*range(29,36),49,50,51)}
H=Counter((r['id'][0],r['frozen']) for r in M)
assert [[H[f,a] for a in ['2+','1','0']] for f in 'AG']==[[13,6,2],[21,8,8]]
C=[j for r in M for j in r['comparisons']]
assert len(C)==116 and len({j['url'] for j in C})==95
assert all(len(set(c['url'] for c in r['comparisons']))==2 for r in M)
assert Counter(c['basis'] for c in C)=={'frozen':82,'supplement':34}
assert sum(str(c.get('date_basis','')).startswith('year in frozen') for c in C)==27
assert len(I)==255 and len(R)==100
print('Whole uses by class',H)
print('Local findings',Counter(r['status'] for r in M))
print('Multiplicity example, thresholds rounded only at the end')
for m in range(1,5):
    V=3**15*2310**(m*(m+1)//2)
    assert (154**(5*m)>6**5*V)==(m in (2,3))
    print(m,'%.2f'%((6*V**.2)**(1/m)))
s=2
for i in range(15):
    t=(3*s+1)//2
    assert all(u<t<=(3*u+1)//2 for u in range(s,t))
    s=t
print('Checked the first fifteen sharpness gaps for c=1.')

correct=[r for r in M if r['id']!='G07']
assert len(correct)==57 and Counter(r['frozen'] for r in correct)=={'2+':33,'1':14,'0':10}
U=Counter(j['url'] for j in C)
assert Counter(U.values())=={1:80,2:11,3:3,5:1}
worst=U.most_common(1)[0][0]
assert {r['id'] for r in M if worst in {c['url'] for c in r['comparisons']}}=={'A05','A08','A19','A20','G34'}
for group in [M,correct]:
    totals=[sum(all(c['url']!=url for c in r['comparisons']) for r in group) for url in U]
    assert min(totals)==len(group)-5
    print('One-URL deletions',len(group),sorted(Counter(totals).items()))

for m in (5,6):
    assert 154**(5*m)<=6**5*(3**15*2310**(m*(m+1)//2))
assert [z for z in range(-3,4) if math.prod(p for p,r in zip((2,3,5,7,11),(1,0,0,1,1)) if (z-r)%p==0)>=154]==[1]

from itertools import permutations,combinations
def verify_visits(n,L,T):
    relation=any(b*x+a*z==(a+b)*y for x,y,z in permutations(T,3) for a in range(1,L) for b in range(1,L-a))
    triple=False
    for d in range(n):
        q=n//math.gcd(n,d)
        for x in T:
            points={(x+d*t)%n for t in range(L)}&T
            if q<=4*L:assert len(points)<=1
            if len(points)>=3:triple=True
    assert triple==relation
    return triple
assert verify_visits(64,4,{0,1,3})
tested=0
for n in (47,64,79,96):
    for L in range(3,8):
        m=(n+4*L-1)//(4*L)
        for k in range(1,m+1):
            for R0 in combinations(range(m),k):
                verify_visits(n,L,set(R0));tested+=1
print('Cyclic tests, all nonempty subsets and all steps',tested)


P=read('route/paths.json')
assert [(160-len(b['absent']),sum(int(x['consumer']) not in b['absent'] for x in M)) for k,b in sorted(P.items())]==[(150,54),(150,54),(147,54),(153,56),(147,53)]
assert len(set((r['prerequisite'],r['consumer']) for r in M))==56
assert next(r['status'] for r in R if r['id']=='G07')=='scope'
assert next(r['status'] for r in R if r['id']=='R05')=='derived'
assert {i['id'] for i in correct if i['status']=='open'}=={'G08','G13','G14','G17','G31'}
print('Five export profiles, 56 unique example edges and G07 scope correction passed.')
