"""Keep comparable methods, explicit-unit comparisons and independent uses distinct."""
import sys,csv
from collections import Counter
from pathlib import Path
from itertools import combinations
from single32 import R,read,save
from pins43 import TABLES


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    items=read('whole38')
    assert len(items)==208 and sum(not r['consumer'] for r in items)==69
    selected=[r for r in items if r['id']=='C02']
    assert len(selected)==1 and not selected[0]['date']
    new=[]
    for t in TABLES:
        with (R.parent/(t+'-uses.csv')).open(newline='') as stream:
            for line,r in enumerate(csv.DictReader(stream),2):
                ref=f'{t}-uses.csv#L{line}'
                code=r['id']
                scope={'C02':'wider method after extensionality','G08':'strict input',
                       'G17':'restricted layers','1359914':'G14 exterior',
                       '1361234':'G13 point comparison'}.get(code)
                if code=='G31':
                    scope='frame calculation' if r['assessment']=='C' else 'unsuccessful tower comparison'
                assert scope and r['independent']=='unverified'
                new.append([ref,code,scope,r['assessment'],r['application']])
                if r['assessment']!='W':
                    continue
                assert code=='C02' and t=='cluster43'
                u=r['application']
                selected.append(dict(population='wider',id=code,slot=str(len(selected)+1),
                    application=u,resource=u.split('#')[0],repository_or_resource='leanprover-community/mathlib4',
                    origin=ref,pool='method after extensionality',target=r['target'],consumer=r['consumer'],
                    date=r['date'],basis=r['provenance'],locator=r['authors']+' · '+r['theorem'],
                    preserved=r['preserved'],missing=r['missing'],date_or_lead=r['date'],
                    lead_basis='recorded',independence='unverified'))
    assert Counter(x[3] for x in new)=={'W':2,'C':9,'U':2}
    save(out,'changes43','source id scope grade application',new)
    items.extend(selected[1:])
    assert len(items)==210 and len({(r['id'],r['application']) for r in items})==210
    save(out,'whole43',' '.join(items[0]),[[x[k] for k in items[0]] for x in items])
    tests=[]
    for a,b in combinations(selected,2):
        same=a['slot']!='1'
        tests.append(['C02',a['application'],b['application'],
              'Same explicit invocation of Scheme.Hom.appLE_map.' if same else
              'Toric use and Mathlib section-map identity. Dependence on the same underlying pullback convention remains to be traced.',
              'unverified'])
    save(out,'pairs43','id left right relationship independent',tests)
    old=read('pairs38')+read('extra-pairs41')
    assert len(old)==50 and all(r['independent']=='unverified' for r in old) and len(tests)==3
    keys=[r['id'] for r in read('status38') if r['population']=='wider']
    assert len(set(keys))==len(keys)==197
    rows=[]
    for rule,include in [('method',True),('hold both map uses',False)]:
        for dated,col in [('register',None),('dated','date'),('including leads','date_or_lead')]:
            hits=Counter(r['id'] for r in items if r['population']=='wider'
                         and (include or r['pool']!='method after extensionality')
                         and (not col or r[col]))
            assert set(hits)<=set(keys)
            a,b,c=[sum(min(hits[k],2)==j for k in keys) for j in range(3)]
            rows.append([rule,dated,len(keys),sum(hits.values()),a,b,c,a+b])
    assert [(r[3],r[4],r[7]) for r in rows]==[(129,84,182),(36,172,186),(118,93,184),
                                              (127,84,183),(34,173,187),(116,93,185)]
    save(out,'wider43','scope dates denominator records need_first one two_or_more need_second',rows)
    for row in rows:
        print(*row)
    gaps=read('gaps42')
    assert len(gaps)==11
    def report(x):
        if x['population']!='wider':
            return list(x.values())
        _,_,n,_,a,b,c,d=rows[0]
        return ['wider','comparable after extensionality',n,a,b,c,d]
    save(out,'gaps43',' '.join(gaps[0]),[report(x) for x in gaps])
    print('Pair comparisons, independently verified',len(old)+len(tests),0)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
