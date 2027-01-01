# Named arguments grouped by immediate recipient from an independent reading.
# 0 is a local hypothesis or tuple at the displayed level.
groups={
 1359921:[(1359580,1359917,1359920)],
 1359917:[(1359588,1359916)],
 240299:[(0,240294),(0,240298)], # inner HostHyp, separate pair of reciprocities
 1038776:[(1036298,1038775)],
 1038800:[(1038799,1038739),(1038741,1038739),(1038760,1038739,1038741),
          (0,1038739,1038799,1038741,1038760)],
 1361227:[(0,1361184),(0,1361224),(0,1361193),(0,1361226)],
 1361228:[(0,1288153),(0,1271835),(0,1275840),(0,1361221),(0,613861)],
 1361230:[(1276049,1276040),(0,1276021),(0,1361193),(0,1361229)],
 177043:[(172005,171847),(172042,172005),(172017,172042),(172050,172017,172005,171847),
         (172705,172188,172675),(173261,172005),(173225,173261,172042,172050),(172745,173225),
         (173270,172017,172050,172108),(173590,172005),(173589,172017,172050,173590,173661),
         (173562,173589,173270,172017),(173857,177007),
         (173836,172188,172705,172745,173270,173855,173562,173857,177008,177042)],
 144601:[(0,144555),(0,144593),(0,144600)],
 1038943:[(1038838,1038804),(1038839,1038804),(1038840,1038804),
          (105315,88175),(1038864,1038824,88175,105315,1038865,846450,846299,1038831,1038833,
           1038835,1038838,1038839,1038840,1038933,1038938,1038942),
          (0,1010024),(0,1036591),(0,1038807)],
 173836:[(0,173674),(0,173677),(0,173689),(0,152456),
         (0,173696,173697,173706,173707),(0,173701),
         (173719,173720),(0,136521),(0,173724),
         (0,173690,173691,136521),(173763,172739),
         (0,173798,173804),(0,173691,172739,173762,173809),(0,173729),(0,173691),
         (0,173829,173832,173833,173834,173835),
         (0,173761,173769,173770,173793,173794,173797,173807,173808),
         *[(0,k) for k in [173715,173718,173737,173742,173747,173792,173815,173817,173828]]]
}
implicit={
1038800:[88007,1033722,1033766],1361228:[1275422,1275688],
1038943:[88007,88152,105158,450954,1033722,1033766,1033768,1036310,1036612,1036666,1036725,1037595,1038732],
173836:[142799]}

from itertools import combinations
import csv
import sys
from pathlib import Path
from copy import deepcopy
from collections import Counter


def classify(g):
    ans={}
    for c,items in g.items():
        ids=set().union(*items,set(implicit.get(c,[])))-{0}
        for a,b in combinations(sorted(ids),2):
            feed={rec for rec,*args in items if rec in [a,b] and a+b-rec in args}
            joint={rec for rec,*args in items if a in args and b in args}
            rel='context' if {a,b}.intersection(implicit.get(c,[])) else (
                'feeds' if feed else 'joint' if joint else 'separate')
            ans[c,a,b]=(rel,*[' '.join(map(str,sorted(v))) for v in (feed,joint)])
    return ans


def run(out):
    # Adjudicate the two first readings. Keep both initially contested outcomes.
    final=deepcopy(groups)
    final[173836].remove((0,173690,173691,136521))
    final[173836].append((0,173690,173691))  # Nat.mul_pos intervenes
    final[1361228].append((613861,1288153))  # direct refinement
    final[1361230].remove((1276049,1276040))  # rewrite
    final[1361230]+=[(0,1276049),(0,1276040),(1361229,1361193)]  # hj
    other=deepcopy(final)
    other[173836].append((173674,173677))
    other[1361230].append((1276021,1361193))
    nine=other[1038943]
    i=next(i for i,row in enumerate(nine) if row[0]==1038864)
    nine[i]=tuple(x for x in nine[i] if x not in (88175,105315))
    left,right,agreed=map(classify,(other,groups,final))
    assert left.keys()==right.keys()==agreed.keys()
    contested=[k for k in sorted(left) if left[k]!=right[k]]
    assert len(contested)==36 and sum(left[k][0]!=right[k][0] for k in contested)==35
    assert all(agreed[k] in (left[k],right[k]) for k in agreed)
    with (out/'paths30-readings.csv').open() as f:
        recorded={(int(r['c']),int(r['left_id']),int(r['right_id'])):
                    (r['relation'],r['recipient'],r['common_recipient'])
                    for r in csv.DictReader(f) if int(r['c']) in final}
    assert len(recorded)==1838 and agreed==recorded
    with (out/'disputes30.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['consumer','left_id','right_id']+
            [p+'_'+key for p in ('first','second','resolved')
             for key in ('relation','recipient','common_recipient')])
        for k in contested:
            w.writerow([*k,*left[k],*right[k],*agreed[k]])
    print(len(recorded),Counter(v[0] for v in recorded.values()),len(contested),'adjudications')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
