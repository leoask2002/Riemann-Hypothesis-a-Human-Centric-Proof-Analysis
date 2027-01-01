"""Carry the 64 candidate bodies forward without conflating them with the main registers."""
import csv,sys
from collections import Counter,defaultdict
from pathlib import Path
from single32 import R, read, save
from pins40 import TABLES


MEETINGS={
 (1075226,1209863):('geometry40.md','Theta fit and evaluation set the common grid. The covolume result uses the Hilbert–Samuel upper estimates on the geometric side.','No earlier bundle choice at that grid with these analytic tests.'),
 (1075226,1209866):('geometry40.md','The theta threshold must permit a compatible extension and the same row selection from the geometry using the volume lower bound.','The regularized theta integral and separate lattice counts give no common extension.'),
 (1209863,1209866):('geometry40.md','The bounded injection uses G7 and the positive-dimensional volume lower estimate with a common shifted target and subsequence.','No combined estimate for the indicated metrics and injection.'),
 (1269872,1271328):('lemma40.md','Use finite simultaneous separation, then bound scaled values and cancel the common positive factor.','The group and quotient steps alone give no uniform separation-count comparison.'),
 (1269872,1271777):('lemma40.md','The class test enters the inverse limit only through the all-layer estimate from counting.','No compatible canonical lifts carrying these prescribed evaluations.'),
 (1269872,1272145):('lemma40.md','The class test feeds counting and the strict bound on the auxiliary field before descent and local duality.','No transport from the separated classes to the final local bound.'),
 (1271328,1271777):('lemma40.md','The finite order estimate must hold on the same canonical layers used for passage to strict length.','Separate cardinality and roots of unity arguments lack this common family.'),
 (1271328,1272145):('lemma40.md','The order comparison reaches the local estimate through the strict-length limit and descent.','No proof combining the varying finite count and local correction.'),
 (1271777,1272145):('lemma40.md','Descend the strict length to the original field before adding the local duality correction.','No source proving this length transfer and the duality estimate together.'),
 (1271037,1271979):('orbit40.md','The same orbit expression and group size enter the integral stabilizer estimate before logarithmic absorption.','The Voronoi application compares groups only away from small primes.'),
 (1360418,1360972):('twist40.md','Minus and outside plus estimates share the field and weight range. The dyadic contribution is added separately.','No signed arithmetic budget on the common window.'),
 (1365450,1378834):('twist40.md','Feed one specialized tuple into the local test, then use the implication on two inequivalent twists.','Earlier specialization and duality examples leave the local quotient and determinant twist open.')
}


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    items={r['body']:r for r in read('extra39')}
    untreated={k for k,v in items.items() if not v['references']}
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
                    scope={'G17':'tower descent','G31':'extremal model'}[k]
                    assert r['assessment']=='C'
                allrows.append([ref,k,scope,r['assessment'],r['application']])
    print('additional evidence',Counter((a[2],a[3]) for a in allrows))
    assert len(allrows)==20 and len(new)==14
    save(out,'changes40','source id scope grade application',allrows)
    for k,ls in new.items():
        a=items[k]
        assert not a['references']
        a['references']=' '.join(p for p,r in ls)
        a['grades']=' '.join(r['assessment'] for p,r in ls)
        cnt=sum(r['assessment']=='W' for p,r in ls)
        assert len({r['application'] for p,r in ls})==len(ls)
        a.update(whole=cnt,first_gap=int(cnt==0),second_gap=int(cnt<2))
    assert sum(bool(r['references']) for r in items.values())==24
    assert Counter(int(r['whole']) for r in items.values())=={2:3,1:2,0:59}
    save(out,'extra40',' '.join(next(iter(items.values())).keys()),[list(r.values()) for r in items.values()])
    pairs=read('extra-pairs39')
    assert {k for k,v in items.items() if int(v['whole'])==2}=={r['body'] for r in pairs}
    assert len(untreated)==54 and len(untreated-set(new))==40
    print('Remaining', Counter(items[k]['role'] for k in untreated-set(new)))
    joint=read('joint39')
    assert len(joint)==30
    selected=[r for r in joint if {r['first'],r['second']}<=untreated]
    assert len(selected)==12
    inputs={r[k] for r in selected for k in ('first','second')}
    assert inputs|{'1271985'}==new.keys() and len(inputs)==13
    rows=[]
    for j in selected:
        i,k=j['first'],j['second']
        note,sharing,absent=MEETINGS[int(i),int(k)]
        assert j['projected_pair']=='1'
        assert (R.parent/note).exists()
        rows.append([i,k,j['user'],items[i]['target'],items[k]['target'],j['consumer'],
                     items[i]['references'],items[k]['references'],sharing,absent,note,0,1,1,'unverified'])
    assert len({r[2] for r in rows})==5 and len(MEETINGS)==len(rows)
    save(out,'meetings40','left right user left_target right_target consumer left_sources right_sources preserved_dependency gap review whole first_gap second_gap independent',rows)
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
    for rule,x,y,z in [('method',2,1,1),('hold_mixed',2,1,0),('hold_tuple',2,0,1),
                       ('hold_one_lift',1,1,1),('hold_mixed_tuple_lifts',0,0,0)]:
        add('additional',rule,[{'1199760':x,'1270962':y,'1271979':z}.get(k,int(r['whole'])) for k,r in items.items()])
    add('additional','entire statement',[0]*len(items))
    add('direct meetings','selected subset',[0]*len(selected))
    assert [(r[3],r[6]) for r in totals]==[(31,50),(32,33),(84,183),(20,23),(33,34),
        (59,61),(60,61),(60,61),(59,62),(62,62),(64,64),(12,12)]
    save(out,'gaps40','population scope denominator need_first one two_or_more need_second',totals)
    assert len(read('pairs38'))==46 and len(pairs)==3 and not any(
        k['independent']!='unverified' for k in read('pairs38')+pairs)
    for row in totals:
        print(*row)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
