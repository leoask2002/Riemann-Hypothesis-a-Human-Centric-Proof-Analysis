"""A separate call grouping from a reading of ten Lean bodies before comparing the tables."""
from itertools import combinations, product
from pathlib import Path
import csv
import sys
from collections import Counter


# Each row lists recipient followed by named outputs directly supplied to it.
# Zero means the outer conjunction. Collapse identical calls and ignore order.
groups = {
    245507: [(245421,245506)],
    315104: [(309141,315103)],
    315681: [(315680,315127)],
    315764: [(315762,315763)],
    454905: [(454904,354715)],
    620641: [(616127,616136),
             (0,616127,620635)],
    620732: [(620664,620674),
             (620674,620675,400978,401239,620688,411503,411522,411567,411572,411586,411755,411757,620692,397258,620731),
             (400978,358820,401198),
             (358820,333495),
             (401198,401224),
             (401239,401407,401412,401424,401578,409650,411472),
             (401424,334823),
             (401578,334823,408604,409232),
             (409232,408604),
             (409650,409666,355064,354632),
             (354632,354715,355007,355064),
             (411472,408604),
             (620688,620690,355064,412079,412518),
             (412079,355064,354632),
             (411586,411630),
             (411755,411630)],
    622505: [(621609,621744),
             (621610,621609,620916),
             (620916,621755,622502,622504),
             (622502,621642)],
    780357: [(780319,780348,780320),
             (780320,780348)],
    780363: [(621609,621650),
             (621610,621609,780362),
             (780362,621755,622502,622504),
             (622502,621642)],
}
implicit={315764:[113962,123198],622505:[113962],780357:[113962],780363:[113962]}


def read():
    rows={}
    ties=[]
    for c,calls in groups.items():
        feeds, joint = set(),set()
        ids = set(implicit.get(c,()))
        for to,*args in calls:
            ids.update(args)
            if to:
                ids.add(to)
                feeds.update(tuple(sorted([to,arg])) for arg in args)
            joint.update(combinations(sorted(args),2))
        for a,b in combinations(sorted(ids),2):
            if (a,b) in feeds & joint:
                ties.append((c,a,b))
            if (a,b) in feeds:
                relation='feeds'
            elif (a,b) in joint:
                relation='joint'
            elif set(implicit.get(c,())) & {a,b}:
                relation='context'
            else:
                relation='separate'
            rows[c,a,b]=relation
    return rows,ties


def generators():
    # In Q(sqrt(p1),...,sqrt(pd)) with distinct primes, a basis consists of
    # squarefree products. Rows here are coordinates in that basis.
    # Compute degree from sign-change stabilizers, including proper subfields.
    rows=points=0
    for dim in (1,2,3):
        masks=range(1<<dim)
        opt=[tuple(int(a==j) for a in masks) for j in masks]
        opt.extend([tuple(1 for a in masks),tuple(-1 if a%2 else 1 for a in masks)])
        def fixed(v):
            return {g for g in masks if all(not w or not ((g&a).bit_count()%2)
                                        for a,w in enumerate(v))}
        for zs in product(opt, repeat=2):
            both=fixed(zs[0]) & fixed(zs[1])
            n=(1<<dim)//len(both)
            def good(a,b):
                return fixed([a*u+b*v for u,v in zip(*zs)])==both
            assert any(good(1,t) for t in range(n))
            assert sum(good(a,b) for a,b in product(range(n),repeat=2))>=n
            rows+=1
            points+=n*n
    print(rows,"two-generator lists,",points,"coefficient vectors")


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    generators()
    rows,ties=read()
    with (Path(sys.argv[1])/'paths29-readings.csv').open() as f:
        data=list(csv.DictReader(f))
    assert len(rows)==len(data)==794
    assert rows=={tuple(int(r[k]) for k in ['c','left_id','right_id']):r['relation'] for r in data}
    assert len(ties)==4
    print(Counter(rows.values()),'also siblings',ties)
