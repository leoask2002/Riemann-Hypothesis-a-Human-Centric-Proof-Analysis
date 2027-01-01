"""Separate earlier uses of local steps, new deductions, structural meetings and the fixed registers."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import sys
from pins52 import sources,receipt,read
from single32 import save

TESTS={
    '1174365':('Bound every tower constant by a single sum of absolute values.','Finset.single_le_sum'),
    '1180017':('Bound all metric changes by a single sum of absolute values.','Finset.single_le_sum'),
    '1187125':('Identify a limit using eventual equality and Hausdorff uniqueness.','tendsto_nhds_unique'),
    '1195404':('Force nonzero from restriction of all prime divisors to a finite set.',''),
    '1197366':('Expand the logarithm of a positive natural number over prime exponents.','Natural logarithm factorization'),
    '621623':('Eliminate the first dependent equality before using the second as an ordinary equality.','eq_of_heq'),
    '849755':('Reverse the specific level equivalence in the generated series proof.',''),
    '800206':('Descend a fibre-constant map and recover the composite.',''),
    '1349213':('Keep one coefficient isomorphism across the comparisons.',''),
    '968290':('Evaluate both eventual assertions at one parameter above two thresholds.',''),
}
NOTES={
    '800206':'Shared right inverse infrastructure. Identical full proof not established.',
    '1349213':'Two articles. The earlier inputs behind their identifications require a source genealogy.',
    '968290':'Common order laws for maximum. The two eventual implications are in different arguments.',
}


def run(out):
    uses=sources()
    local=[]
    pairs=[]
    comp=[]
    sites={r['key']:r for r in read(out/'routes52.csv')}
    assert sites.keys()==TESTS.keys()|{'203033'}
    for k,route in sites.items():
        rows=[(s,r) for s,r in uses.items() if r['id']==k]
        for ref,r in rows:
            comp.append([ref,'local' if k in TESTS else 'audit only',route['name'],route['consumer_name'],*r.values()])
        if k not in TESTS:
            assert len(rows)==1 and rows[0][1]['assessment']=='C'
            continue
        scope,shared=TESTS[k]
        W=[s for s,r in rows if r['assessment']=='W']
        assert len(W)==len(set(uses[s]['application'] for s in W))
        for i,j in combinations(W,2):
            pairs.append([k,i,j,shared or 'unresolved',NOTES.get(k,'Both applications use the same named result.'),1])
        local.append([k,scope,len(W),int(not W),int(len(W)<2),int(bool(shared) or len(W)<2),1,1,' '.join(s for s,r in rows)])
    assert len(set(r['application'] for r in uses.values() if r['assessment']=='W'))==15
    assert len(pairs)==8 and len(local)==10
    assert [sum(r[i] for r in local) for i in (3,4,5,6,7)]==[1,2,7,10,10]
    save(out,'crosswalk52','record scope owner_name consumer_name '+' '.join(next(iter(uses.values())).keys()),comp)
    save(out,'local52','id inference whole need_first need_second collapse_shared_second exact_gap independent_gap records',local)
    save(out,'dependence52','id left right common_result limitation independent_gap',pairs)
    # Recount the prior register from its explicit whole application references.
    old=receipt('register51')
    cnt=Counter()
    hist=receipt('whole44')
    for r in old:
        if r["id"]=="G07":
            assert not r["count"] and r["population"]=="forwarding"
            continue
        indexes=[int(x)-2 for x in r['whole44_lines'].split()]
        W=[hist[i] for i in indexes]
        for q in W:
            assert (r['population'],r['id'])==(q['population'],q['id'])
        n=len(W)+int(r['id']=='A13' and r['population']=='operation')
        assert n==int(r['count']) and int(r['independent_gap'])==1
        cnt[r['population'],0]+=1
        cnt[r['population'],1]+=int(n==0)
        cnt[r['population'],2]+=int(n<2)
    totals=[[p,*[cnt[p,i] for i in range(3)]] for p in ('operation','junction','wider')]
    assert [t[1:] for t in totals]==[[65,31,50],[34,32,33],[197,82,182]]
    assert len(old)==297
    save(out,'totals52','population denominator need_first need_second',totals+[['new local',10,1,2],['new local exact',10,10,10]])
    print('Historical gaps',totals)
    # Test the scalar envelope, including the empty family and signed inputs.
    n=0
    for l in range(6):
        for a in product(range(-3,4),repeat=l):
            M=max((0,)+a)
            assert 0<=M<=sum(map(abs,a)) and all(x<=M for x in a)
            for r in (1,2,3,10):
                assert M<=r*M
            n+=1
    assert n==19608 and max(1,-1)>sum((1,-1))
    print('Signed families',n)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    run(Path(sys.argv[1]))
