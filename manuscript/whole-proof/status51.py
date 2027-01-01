"""Update the comparison register and keep local, exact and structural scopes apart."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
from pins51 import sources,receipt,HERE,read
from single32 import save

SCOPE={
    '1155957':'Retain the single constant twists and multiply by the degree.',
    '1156196':'Repeat the same shift in the second declaration.',
    '1188125':'Pass from two signed endpoint bounds to one absolute bound.',
    '1205400':'Apply a common scalar in all multilinear slots.',
    '1364559':'Use reciprocity and local detection at one remaining place.',
}
WHY={
    '1155957':'Two applications of the same constant-shift lemma in one article.',
    '1156196':'The same two clients and lemma as 1155957.',
    '1188125':'Common endpoint lemma abs_le_max_abs_abs.',
    '1205400':'Common multilinear lemma map_smul_univ.',
    '1364559':'Shared product or invariant formula in different settings. Derivation history unresolved.',
    'A13':'Shared Cauchy estimate. Distinct texts and applications, source dependence unresolved.'
}


def run(out):
    fresh=sources()
    before=receipt('register44')
    old=receipt('whole44')
    body={r['key']:r for r in read(out/'routes51.csv')}
    assert len(before)==297 and len({(r['population'],r['id']) for r in before})==297
    assert set(body)==set(SCOPE)|{'A12','A13','K14','K30'}
    registers=[]
    cases=[]
    pairs=[]
    local=[]
    for k,route in body.items():
        entries=[(i,r) for i,r in fresh.items() if r['id']==k]
        whole=[(ref,r['application']) for ref,r in entries if r['assessment']=='W']
        assert len(set(x[1] for x in whole))==len(whole)
        if k in SCOPE:
            level='selected local inference'
            name=SCOPE[k]
            n=len(whole)
            local.append([k,name,n,int(not n),int(n<2),1,1,' '.join(i for i,r in entries)])
        elif k in ('A12','A13'):
            level='operation'
            name=next(r['title'] for r in before if r['id']==k and r['population']=='operation')
            historical=[(f'receipts/whole44.csv#L{i}',r['application']) for i,r in enumerate(old,2)
                        if r['id']==k and r['population']=='operation']
            assert (len(historical),len(whole))==((2,1) if k=='A13' else (0,0))
            if k=='A13':
                whole=historical+whole
        else:
            level='four-file observation'
            r=next(s for s in receipt('focus50') if s['key']==k)
            assert int(r['count'])==0 and not whole and route['target']==r['target']
            name=r['operation']
        for ref,r in entries:
            cases.append(dict(ref=ref,scope=level,operation=name,**r))
        for (i,a),(j,b) in combinations(whole,2):
            if i.startswith('receipts/') and j.startswith('receipts/'):
                continue
            assert a!=b
            pairs.append([k,i,j,a,b,int(k in SCOPE and k!='1364559'),WHY[k],'unverified'])
    assert len(pairs)==9 and len(local)==5 and sum(r[2] for r in local)==11
    assert len({r['application'] for r in cases if r['assessment']=='W'})==10
    save(out,'crosswalk51',' '.join(cases[0]),[list(r.values()) for r in cases])
    save(out,'local51','id inference count first_gap second_gap independent_gap exact_gap refs',local)
    save(out,'dependence51','id first second left right shared_proof reason independent',pairs)
    for r in before:
        if r['population']=='forwarding':
            assert r['id']=='G07' and not r['count']
            registers.append({**r,'new_refs':''})
            continue
        added=[s for s in cases if s['scope']==r['population'] and s['id']==r['id']]
        n=int(r['count'])+sum(s['assessment']=='W' for s in added)
        assert (int(n==0),int(n<2))==(int(r['first_gap']),int(r['second_gap']))
        if r['id']=='A13' and r['population']=='operation':
            assert n==3
        registers.append({**r,'count':n,'new_refs':' '.join(s['ref'] for s in added)})
    assert sum(int(r['count'] or '0') for r in registers)==sum(r['population']!='local' for r in old)+1
    save(out,'register51',' '.join(registers[0]),[list(r.values()) for r in registers])
    gaps=receipt('gaps50')
    for pop in ['operation','junction','wider']:
        group=[r for r in registers if r['population']==pop]
        f=sum(int(r['first_gap']) for r in group)
        s=sum(int(r['second_gap']) for r in group)
        assert sum(int(r['independent_gap']) for r in group)==len(group)
        assert list(next(r for r in gaps if r['population']==pop).values())[2:]==list(map(str,[len(group),f,s-f,len(group)-s,s]))
        print(pop,Counter(r['grade'] for r in group),'first',f,'second',s)
    for label,counts in [('local method',[r[2] for r in local]),
                         ('collapse named shared proofs',[1 if r[0]!='1364559' else r[2] for r in local]),
                         ('require odd coefficients at last place',[r[2] if r[0]!='1364559' else 0 for r in local]),
                         ('exact statement',[0]*len(local))]:
        f=counts.count(0)
        s=f+counts.count(1)
        gaps.append(dict(population='five selected inferences',scope=label,denominator=len(local),need_first=f,
                         one=s-f,two_or_more=len(local)-s,need_second=s))
    save(out,'gaps51',' '.join(gaps[0]),[list(r.values()) for r in gaps])
    print('New comparisons',Counter((r['scope'],r['assessment']) for r in cases))


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
