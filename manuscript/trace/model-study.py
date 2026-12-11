"""Planned contrasts. No argument uses only the artificial fixture. Supply your own JSON file to score another balanced design."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from pathlib import Path
import sys,json,statistics,math
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('cases.json')
j=json.loads(p.read_text(encoding='utf8'))
rows=j['assignments']
planned=set((q,m,a,i) for q in j['problems'] for m in j['models'] for a in 'ABNSWCO' for i in range(j['replicates']))
observed=[(r['problem'],r['model'],r['arm'],r['replicate']) for r in rows]
assert len(observed)==len(set(observed)) and set(observed)==planned
assert all(r['result'] in ('pass','fail','abstain','timeout') for r in rows)
assert all(r['signature'] in ('A','B','both','neither') for r in rows)
assert all(r['signature']=='neither' for r in rows if r['result']!='pass')
assert {r['expert_minutes'] for r in rows if r['arm'] in 'SWC'}=={j['active_minutes']}
assert all(r['expert_minutes']==0 for r in rows if r['arm'] not in 'SWC')
keys=['signature','neutral_match','expert_mix_minus_search','search_minus_control','witness_minus_control','checks_minus_control','success_lift']
def metrics(g):
    def mean(a,fn):return statistics.mean([F(fn(r)) for r in g if r['arm']==a])
    s=lambda a:mean(a,lambda x:(x['signature'] in ('A','both'))-(x['signature'] in ('B','both')))
    p=lambda a:mean(a,lambda x:x['result']=='pass')
    return [(s('A')-s('B'))/2,mean('N',lambda x:x['signature']!='neither'),(p('W')+p('C'))/2-p('S'),p('S')-p('O'),p('W')-p('O'),p('C')-p('O'),(p('A')+p('B'))/2-p('N')]
by_problem=[metrics([r for r in rows if r['problem']==pr]) for pr in j['problems']]
print(j['label'],len(rows),'assigned attempts')
for key,values in zip(keys,zip(*by_problem)):
    mean=statistics.mean(values)
    print(key,mean,'problem-level SE',statistics.stdev(values)/math.sqrt(len(values)) if len(values)>1 else 'undefined')
if len(sys.argv)==1:
    assert j['synthetic'] and len(rows)==28
    assert [statistics.mean(t) for t in zip(*by_problem)]==[F(1,2),F(1,4),F(3,8),F(0),F(1,2),F(1,4),F(1,2)]

assert __debug__ and len(set(j['problems']))==len(j['problems']) and len(set(j['models']))==len(j['models'])
assert j['models'] and j['problems'] and j['replicates']>0
H=j['availability']
assert set(H)==set(j['problems']) and set(H.values())<={0,1}
for arm in 'ABNSWCO':
    g=[x for x in rows if x['arm']==arm]
    total=len(g)
    cnt=Counter((r['signature'] if r['result']=='pass' else r['result']) for r in g)
    names=['A','B','both','neither','fail','abstain','timeout']
    assert sum(cnt[s] for s in names)==total
    print(arm,'verified',F(sum(cnt[x] for x in names[:4]),total),'all-assignment rates',[(s,str(F(cnt[s],total))) for s in names])
groups={h:[v[2] for pr,v in zip(j['problems'],by_problem) if H[pr]==h] for h in (0,1)}
for h,g in groups.items():print('H',h,'problems',len(g),'expert contrast',statistics.mean(g) if g else 'undefined')
value=statistics.mean(groups[1])-statistics.mean(groups[0]) if all(groups.values()) else None
se=math.sqrt(sum(statistics.variance(g)/len(g) for g in groups.values())) if all(len(g)>=2 for g in groups.values()) else None
print('interaction',value if value is not None else 'undefined','SE',se if se is not None else 'undefined')
if len(sys.argv)==1:assert value==F(1,4) and se is None

if len(sys.argv)==1:
    # Perfect signature switching with equal success under all conditions.
    demo=[{**x,'result':'pass','signature':x['arm'] if x['arm'] in 'AB' else 'neither'} for x in rows]
    assert metrics(demo)[0]==1 and metrics(demo)[-1]==0
