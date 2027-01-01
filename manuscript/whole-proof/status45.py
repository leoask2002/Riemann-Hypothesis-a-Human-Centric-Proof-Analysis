"""Reconcile the targeted audit with the previous register. No historical credit across populations."""
from collections import Counter
import csv
from pathlib import Path
import sys
from pins45 import TABLES,HERE
from single32 import read,save


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    entries=[]
    for table in ['minor44']+TABLES:
        name=table+'-uses.csv'
        with (HERE/name).open(newline='') as f:
            for line,r in enumerate(csv.DictReader(f),2):
                assert all(r.values()) and r['independent']=='unverified'
                entries.append(dict(ref=f'{name}#L{line}',**r))
    assert len(entries)==36 and Counter(r['assessment'] for r in entries)=={'W':10,'C':19,'U':7}
    assert len({(r['id'],r['application']) for r in entries})==len(entries)
    old=read('pilot44')
    ops={r['id']:r for r in read('blind-gaps44') if r['scope']!='off path'}
    assert len(old)==len(ops)==21 and {r['id'] for r in entries[2:]}==ops.keys()
    assert all(ops[r['id']]['target']==r['target'] for r in entries)
    prior={r['url']:r['span_sha256'] for r in read('pins44')}
    assert all(r[k] in prior for r in entries[:2] for k in ('target','consumer','step','application'))
    order=sorted(entries,key=lambda r:r['id'])
    save(out,'crosswalk45',' '.join(order[0]),[list(r.values()) for r in order])
    scopes={63:'residue power to ideal membership',64:'periodic index replacement',
            102:'conditional signed regrouping',143:'two-degree rescaling',
            144:'prime support reindexing',146:'aligned signed total'}
    def num(r):
        return int(r['id'][-3:])
    save(out,'changes45','source id scope grade application',[
        [r['ref'],r['id'],scopes.get(num(r),ops[r['id']]['operation']),r['assessment'],r['application']]
        for r in order if r['ref'].split('-')[0]!='minor44'])
    relations={
        64:'Two contexts. Both reduce a periodic power by the same Euclidean division argument. Trace their common library inputs.',
        143:'Different geometric examples. Compare the resolution calculations and their standard blowup sources before inferring independence.',
        144:'Shared Nat.primeFactors_mul. The prime specialization is ours in both cases.',
        146:'Sieve remainder and Chebyshev sums. Shared library arithmetic and file attribution do not certify separate derivations.'}
    pilot=[]
    pairs=[]
    counts={}
    for prev in old:
        i=prev['id']
        obs=[r for r in order if r['id']==i]
        good=[r for r in obs if r['assessment']=='W']
        n=len(good)
        k=num(prev)
        assert (k in scopes)==bool(n) and (k in relations)==(n==2)
        if n==2:
            pairs.append([i,*[x['application'] for x in good],relations[k],'unverified'])
        counts[k]=n
        refs=' '.join(x['ref'] for x in obs)
        assert len(set(r['consumer'] for r in obs))==1
        assert int(prev['count'])==int(k==143)
        pilot.append([i,prev['name'],prev['ownership'],ops[i]['operation'],obs[0]['target'],obs[0]['consumer'],
                      'corrected projection' if k==85 else 'retained',refs,scopes.get(k,''),
                      'W' if n else ('C' if any(r['assessment']=='C' for r in obs) else 'U'),
                      n,int(n==0),int(n<2),1,1])
    save(out,'pilot45','id name ownership recorded_operation target consumer binding evidence local_scope grade count first_gap second_gap exact_target_gap independent_gap',pilot)
    save(out,'pairs45','id left right relation independent',pairs)
    previous=[r for name in ('pairs38','extra-pairs41','pairs43') for r in read(name)]
    assert len(previous)==53 and all(r['independent']!='yes' for r in previous)
    key='population scope denominator need_first one two_or_more need_second'
    gaps=[list(x.values()) for x in read('gaps44') if x['population']!='new target spans']
    def total(data):
        return [len(data),data.count(0),data.count(1),sum(n>=2 for n in data),sum(n<2 for n in data)]
    for domain in ('operation','junction','wider'):
        data=[int(r['count']) for r in read('register44') if r['population']==domain]
        assert next(g[2:] for g in gaps if g[0]==domain)==list(map(str,total(data)))
    for rule,hold in [('local operation',()),('hold signed regrouping',(102,)),
                      ('hold regrouping and residue',(102,63)),('also hold support',(102,63,144)),
                      ('one owner only credited',(63,64,102,78,152)),('exact target',set(counts))]:
        data=[n if i not in hold else 0 for i,n in counts.items()]
        gaps.append(['new target spans',rule,*total(data)])
    save(out,'gaps45',key,gaps)
    assert total(list(counts.values()))==[21,15,2,4,17]
    print('Review 45 local grades',Counter(r[9] for r in pilot),'new',Counter(r['assessment'] for r in entries[2:]))
    print('Remaining first',*[i for i,n in counts.items() if not n])
    print('Independence unverified on',len(previous)+len(pairs),'listed pairs')


if __name__=='__main__':
    run(Path(sys.argv[1]))
