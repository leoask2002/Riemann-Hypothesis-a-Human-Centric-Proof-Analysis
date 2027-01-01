"""Carry the 64 candidate bodies forward without conflating them with the main registers."""
import csv,sys
from collections import Counter,defaultdict
from pathlib import Path
from single32 import R, read, save
from pins39 import TABLES


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    items={r['body']:r for r in read('extra38')}
    assert len(items)==64
    new=defaultdict(list)
    allrows=[]
    for t in TABLES:
        with (R.parent/(t+'-uses.csv')).open(newline='') as stream:
            for lineno,r in enumerate(csv.DictReader(stream),2):
                k=r['id']
                ref=f'{t}-uses.csv#L{lineno}'
                assert r['independent']=='unverified' and r['assessment'] in ('C','W')
                if k in items:
                    row=items[k]
                    assert all(row[col]==r[col] for col in ('target','consumer'))
                    scope='additional'
                    new[k].append((ref,r))
                else:
                    scope={'1156682':'upstream expansion','1480548':'relay','G31':'extremal model'}[k]
                    assert r['assessment']=='C'
                allrows.append([ref,k,scope,r['assessment'],r['application']])
    print('additional evidence',Counter((a[2],a[3]) for a in allrows))
    assert len(allrows)==16 and len(new)==6
    save(out,'changes39','source id scope grade application',allrows)
    for k,ls in new.items():
        a=items[k]
        assert not a['references']
        a['references']=' '.join(p for p,r in ls)
        a['grades']=' '.join(r['assessment'] for p,r in ls)
        cnt=sum(r['assessment']=='W' for p,r in ls)
        assert len({r['application'] for p,r in ls})==len(ls)
        a.update(whole=cnt,first_gap=int(cnt==0),second_gap=int(cnt<2))
    assert sum(bool(r['references']) for r in items.values())==10
    assert Counter(int(r['whole']) for r in items.values())=={2:3,1:1,0:60}
    save(out,'extra39',' '.join(next(iter(items.values())).keys()),[list(r.values()) for r in items.values()])
    pairs=read('extra-pairs38')
    p,q=[r['application'] for _,r in new['1199760'] if r['assessment']=='W']
    pairs.append(dict(body='1199760',left=p,right=q,relation='Graded ideal generation and a Fontaine preimage. Trace sources of the adic lifting arguments before attributing separate derivations.',independent='unverified'))
    assert {k for k,v in items.items() if int(v['whole'])==2}=={r['body'] for r in pairs}
    save(out,'extra-pairs39',' '.join(pairs[0]),[list(r.values()) for r in pairs])
    totals=[]
    def add(pop,rule,counts):
        a,b,c=(sum(k==j for k in counts) for j in (0,1,2))
        assert a+b+c==len(counts)
        totals.append([pop,rule,len(counts),a,b,c,a+b])
    main=read('status38')
    assert len(main)==297
    for pop in ['operation','junction','wider']:
        add(pop,'register',[int(r['whole_count_38']) for r in main if r['population']==pop])
    add('local','method',[int(r['counted']) for r in read('local38')])
    add('local','narrow',[2-int(r['strict_first_gap'])-int(r['strict_second_gap']) for r in read('local38')])
    for rule,x,y in [('method',2,1),('hold_one_lift',1,1),('hold_tuple',2,0),('hold_both_targets',0,0)]:
        add('additional',rule,[{'1199760':x,'1270962':y}.get(k,int(r['whole'])) for k,r in items.items()])
    add('additional','entire statement',[0]*len(items))
    assert [(r[3],r[6]) for r in totals]==[(31,50),(32,33),(84,183),(20,23),(33,34),
        (60,61),(60,62),(61,61),(62,62),(64,64)]
    save(out,'gaps39','population scope denominator need_first one two_or_more need_second',totals)
    assert len(read('pairs38'))==46 and all(r['independent']=='unverified' for r in read('pairs38')+pairs)
    for row in totals:
        print(*row)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
