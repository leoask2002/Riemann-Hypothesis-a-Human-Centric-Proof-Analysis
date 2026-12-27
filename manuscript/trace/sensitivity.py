"""Trace the change of corpus and certify the largest pairs with disjoint source keys.
Standard library only. Run without -O. Output is deterministic and contains witnesses."""
from pathlib import Path
from collections import Counter
import itertools, json
D=Path(__file__).resolve().parent
def read(p):return json.loads((D/p).read_text(encoding='utf8'))
assert __debug__
allrows=read('../v2/methods/register.json')
rows={r['id']:r for r in allrows if r['id']!='G07'}
grade={(r['id'],r['slot']):r['grade'] for r in read('passages.json')}
P={(k,x['slot']):(grade[k,x['slot']],x['url'].partition('#')[0],x['basis']) for k,r in rows.items() for x in r['comparisons']}
assert len(P)==114 and len(set(u for g,u,b in P.values()))==92
assert {k for k in P if P[k][0]=='U'}=={('G18',2),('G50',2)}
inherited={k:v for k,v in P.items() if v[2]=='frozen'}
assert len(inherited)==80
corrected=P|{('G18',2):('C','https://arxiv.org/pdf/1409.6824','repair'),('G50',2):('C','https://arxiv.org/pdf/1207.4709','repair')}
def allowed(corpus,levels):
    return {i:tuple(corpus[i,j][1] for j in (1,2) if (i,j) in corpus and corpus[i,j][0] in levels) for i in sorted(rows)}
def audit(corpus):
    return [[sum(len(x)>=m for x in allowed(corpus,g).values()) for m in (1,2)] for g in ('W','WC','WCT')]
def matching(edges):
    # Connected components in the graph of edge intersections, retaining parallel edges.
    todo=set(edges); chosen=[]; components=[]
    while todo:
        component={min(todo)}
        while True:
            used={s for k in component for s in edges[k]}
            more={k for k in todo if used.intersection(edges[k])}
            if more==component:break
            component=more
        todo-=component
        assert len(component)<=5
        opts=[]
        for size in range(len(component)+1):
            for subset in itertools.combinations(sorted(component),size):
                if len({u for k in subset for u in edges[k]})==2*size:opts.append(subset)
        best=max(opts,key=len)
        chosen.extend(best)
        components.append(dict(members=sorted(component),selected=best,feasible_by_size=[sum(len(x)==n for x in opts) for n in range(len(component)+1)]))
    assert len({s for i in chosen for s in edges[i]})==2*len(chosen)
    return dict(total=len(edges),maximum=len(chosen),operations=sorted(chosen),keys=edges,components=components)
T=[[sum(row['frozen']==k and sum(P[i,j][0]=='W' for j in (1,2))==n for i,row in rows.items()) for n in range(3)] for k in ('0','1','2+')]
assert T==[[5,5,0],[7,3,4],[16,13,4]]
print('old rows and regraded W columns',T)
report={'old_by_new_whole':T,'samples':{},'matchings':{}}
for label,X,expected,sizes in [('inherited',inherited,[[23,4],[46,29],[47,31]],None),('displayed',P,[[29,8],[55,52],[57,55]],[8,38,39]),('corrected',corrected,[[29,8],[55,54],[57,57]],[8,40,41])]:
    a=audit(X)
    print(label,a)
    assert a==expected
    report['samples'][label]=a
    if sizes is None: continue
    report['matchings'][label]={}
    for grades,n in zip(('W','WC','WCT'),sizes):
        e={i:k for i,k in allowed(X,grades).items() if len(k)==2}
        assert all(len(set(x))==2 for x in e.values())
        q=matching(e)
        assert q['maximum']==n
        report['matchings'][label][grades]=q
        print(label,grades,'without key reuse',n,'of',len(e))
    w={k:v for k,v in X.items() if k not in (('G10',1),('G13',2))}
    report['samples'][label+'_without_Yu_Gallagher']=audit(w)
    assert audit(w)[-1]==[57,53 if label=='displayed' else 55]
    print('without Yu and Gallagher',audit(w))
patterns=Counter(''.join(sorted([P[i,j][0] for j in [1,2]],key='WCTU'.index)) for i in rows)
assert patterns=={'WW':8,'WC':19,'CC':25,'WT':1,'TT':2,'WU':1,'CU':1}
report['displayed_grade_pairs']=patterns


# Distinguish changing an operation from adding one off-register witness.
wcounts={i:len(v) for i,v in allowed(P,'W').items()}
assert wcounts['A09']==2 and wcounts['G16']==0
def profile(counts):return [sum(v>=k for v in counts.values()) for k in [1,2]]
changes=[profile(wcounts),profile(wcounts|{'A09':0}),profile(wcounts|{'G16':1})]
assert changes==[[29,8],[28,7],[30,8]]
assert {i for i,v in allowed(P,'WC').items() if not v}=={'G31','G35'}
report['unit_variants']={'baseline':changes[0],'A09_includes_both_tails':changes[1],'G16_add_graph_witness':changes[2]}
route=read('../v2/route/rows.json')
paths=read('../v2/route/paths.json')
r01=next(r for r in route['rows'] if r['id']=='R01')
path=[r01['left'][0][0],r01['right'][0][0]]
assert route['pair_masks']['R01']==2 and path==[773447,66978]
assert tuple(path) not in {(r['prerequisite'],r['consumer']) for r in allrows}
while path[-1]!=1022210:
    j,mask=paths['1022210']['edges'][str(path[-1])]
    assert mask&2 and j not in path
    path.append(j)
assert len(path)==17 and path[2:4]==[67015,67016] and 514632 in path
print('R01 body path to zeta',path)
report['R01_forward_body_path']=path
(D/'sensitivity.json').write_text(json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf8')
