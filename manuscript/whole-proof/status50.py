"""Reconcile observations with earlier applications at the scope of the local operation."""
from collections import Counter
from pathlib import Path
import sys
from pins50 import sources, receipt, HERE, read
from single32 import save

# A conservative sensitivity screen, including common proof templates or tactics.
SHARED={
    'F11':'Both negate an antitone bound and move the negation through the sum.',
    'F12':'Both use the same kernel lemma for injective postcomposition.',
    'F14':'Both call Nat.card_of_isEmpty.',
    'F36':'Same simultaneous choice tactic. Dependence beyond the tactic is unresolved.',
    'K16':'Both map the factorization by map_dvd.',
    'K32':'Same map_dvd clients as K16.',
    'K17':'Both transport an inverse product using Matrix.map_mul.'
}
OTHER={
    'F01':'Sage discriminant and Mathlib extension criteria. Distinct packages do not establish priority or independence.',
    'F13':'Prime-index quotient and hyperplane count use the same cyclic automorphism count.',
    'F38':'Graph product and reduction norm both factor a nonzero integer. Check the provenance of the valuation grouping.',
    'K08':'Bounded Bezout coefficient and Jacobi symbol use nested remainders. Shared modular arithmetic.',
    'K09':'Rotation and additive character displaced indices in the same library.',
    'K18':'Quadratic integer root and complex conjugation both use preservation of squares.',
    'K33':'Same root and conjugation comparisons as K18.',
    'K24':'CRT and interpolation isolate one summand. Overlapping header authors.',
    'K25':'Witt and arithmetic Frobenius use the same reduction principle.',
    'K26':'Shifted polynomial and four-square descent cancel pure terms. The two choices of coefficients obey different constraints.'
}


def run(out):
    checks,past,fresh=sources()
    old={r['key']:r for r in receipt('alignment48')}
    notes={r['key']:r for r in read(HERE/'blind48.csv')}
    routes={r['id']:r for r in read(out/'routes50.csv')}
    previous={r['key']:r for r in receipt('focus49')}
    assert len(routes)==len(checks)==85 and len(previous)==25
    assert set(routes)==set(checks)=={k for k,r in old.items() if r['body']}-previous.keys()
    assert not previous.keys()&routes.keys()
    assert len(notes)==len(old)==147
    assert Counter(r['alignment'] for r in checks.values())==dict(exact=30,partial=17,context=8,absent=30)
    assert Counter(r['assessment'] for r in fresh.values())==dict(W=20,C=13,U=1)
    assert {r['id'] for r in fresh.values()}-checks.keys()=={'K07'}
    assert all(r['assessment']=='C' for r in fresh.values() if r['id']=='K07')
    changed=[]
    cross=[]
    pairs=[]
    counted=[]
    reuse=[]
    for ref,r in fresh.items():
        k=r['id']
        changed.append([ref,k,notes[k]['operation'],r['assessment'],r['application']])
    save(out,'changes50','source id operation grade application',changed)
    for k,d in checks.items():
        route=routes[k]
        assert route['owner']==old[k]['body'] and route['target']==old[k]['url']
        contained=set(old[k]['prior_target_contains'].split())
        whole=d['old_whole'].split()
        part=d['old_partial'].split()
        assert not set(whole)&set(part)
        for ref in sorted(contained|set(whole)|set(part)):
            u=past[ref]
            grade='W' if ref in whole else 'C' if ref in part else 'no credit'
            reuse.append([k,ref,u['id'],int(ref in contained),u['assessment'],grade])
        matched=[(ref,past[ref]) for ref in whole]
        assert all(r['assessment']=='W' for _,r in matched)
        new=[(ref,r) for ref,r in fresh.items() if r['id']==k]
        full=matched+[(ref,r) for ref,r in new if r['assessment']=='W']
        n=len(full)
        assert n<=2 and len({r['application'] for _,r in full})==n
        if n==2:
            (i,a),(j,b)=full
            pairs.append([k,i,j,a['application'],b['application'],int(a['step']==b['step']),
                          int(k in SHARED),{**SHARED,**OTHER}[k],'unverified'])
        counted.append(dict(key=k,label=route['name'],body=route['owner'],target=route['target'],
                            operation=notes[k]['operation'],initial_pointer=notes[k]['consumer'],
                            consumer=route['consumer'],reference=route['reference'],
                            alignment=d['alignment'],prior_count=len(matched),count=n,
                            first_gap=int(n==0),second_gap=int(n<2),independent_gap=1,
                            distinct_groups=n-int(k in SHARED),
                            whole_refs=' '.join(i for i,_ in full),prior_parts=d['old_partial'],
                            new_refs=' '.join(i for i,_ in new),reason=d['reason'],missing=d['missing']))
        for ref,r in matched:
            cross.append(dict(ref=ref,**{**r,'id':k,'target':route['target'],'consumer':route['consumer'],
                                      'preserved':d['reason'],'missing':d['missing']+' '+r['missing']}))
    cross.extend(dict(ref=ref,**r) for ref,r in fresh.items())
    assert len(cross)==54 and len({r['id'] for r in fresh.values()})==19
    assert {p[0] for p in pairs}==set(SHARED)|set(OTHER) and len(pairs)==17
    assert sum(r[3] for r in reuse)==225 and len({r[0] for r in reuse if r[3]})==37
    assert sum(r['count'] for r in counted)==40 and sum(r['prior_count'] for r in counted)==20
    save(out,'crosswalk50',' '.join(cross[0]),[list(r.values()) for r in cross])
    save(out,'focus50',' '.join(counted[0]),[list(r.values()) for r in counted])
    save(out,'pairs50','id left_ref right_ref left right same_step shared_basis relation independent',pairs)
    save(out,'reuse50','id prior_ref old_id span_contains prior_grade local_grade',reuse)
    print('All mappings',Counter((r[4],r[5]) for r in reuse))
    print('Inside older targets',Counter((r[4],r[5]) for r in reuse if r[3]))
    print('Application URLs',len({r['application'] for r in cross if r['assessment']=='W'}))
    base=list(receipt('gaps49'))
    def row(label,counts,f=None,s=None):
        n=len(counts)
        a=counts.count(0)
        one=counts.count(1)
        if f is not None:
            assert (a,a+one)==(f,s)
        base.append(dict(population='four-file reading',scope=label,denominator=n,need_first=a,
                         one=one,two_or_more=n-a-one,need_second=a+one))
    row('85 from earlier comparisons alone',[r['prior_count'] for r in counted],73,77)
    for group,a,b in [('F',20,23),('K',18,21),('ST',24,24)]:
        row('overlaps '+group,[r['count'] for r in counted if r['key'][0] in group],a,b)
    row('85 overlaps',[r['count'] for r in counted],62,68)
    row('85 collapse shared basis',[r['distinct_groups'] for r in counted])
    hold={'F09','F13','F32','F38','K16','K32','K23','K26'}
    row('85 hold eight specializations',[0 if r['key'] in hold else r['count'] for r in counted])
    row('85 also require negative radicand and hold choice',
        [0 if r['key'] in hold|{'F36'} else r['count']-int(r['key'] in {'K18','K33'}) for r in counted])
    all_rows=list(previous.values())+counted
    assert len({r['body'] for r in all_rows})==38
    row('all located observations',[int(r['count']) for r in all_rows],70,81)
    row('all collapse shared basis',[int(r['distinct_groups']) for r in all_rows])
    assert sum(int(r['count']) for r in all_rows)==71
    assert sum(int(r['independent_gap']) for r in all_rows)==110
    save(out,'gaps50',' '.join(base[0]),[list(r.values()) for r in base])
    print('One use only',*[r['key'] for r in all_rows if int(r['count'])==1])
    print('Still missing',*[r['key'] for r in all_rows if int(r['count'])==0])


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
