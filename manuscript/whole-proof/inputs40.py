"""All last input pairs and path counts inside the fixed Review 38 value graph."""
from collections import Counter,defaultdict
import csv,sys
from functools import lru_cache
from itertools import product
from pathlib import Path
from single32 import read,save,check


def run(w,out):
    for row in read('index38'):
        check(w/row['file'],row['sha256'])
    out.mkdir(exist_ok=True,parents=True)
    with (w/'dag38.csv').open() as f:
        nodes={int(r['node']):r for r in csv.DictReader(f)}
    users={i:list(map(int,r['inputs'].split())) for i,r in nodes.items()}
    suppliers={i:set(map(int,r['suppliers'].split())) for i,r in nodes.items()}

    @lru_cache(None)
    def paths(c,i):
        if c==i:
            return 1
        return sum(paths(p,i) for p in users[c] if i in suppliers[p])

    all_pairs=defaultdict(Counter)
    rows=[]
    counts=Counter()
    with (w/'joins38.csv').open() as f:
        for pos,r in enumerate(csv.DictReader(f),2):
            if int(r['nested']):
                continue
            i,j,c=map(int,(r['i'],r['j'],r['meeting']))
            left=[u for u in users[c] if i in suppliers[u]]
            right=[u for u in users[c] if j in suppliers[u]]
            assert left and right and set(left).isdisjoint(right)
            chosen=tuple(sorted(int(r[k+'_path'].split()[-2]) for k in ('left','right')))
            direct=int(r['direct'])
            assert direct==int(i in left and j in right)
            options=len(left)*len(right)
            count=paths(c,i)*paths(c,j)
            counts[direct,'rows']+=1
            counts[direct,'choices']+=options
            counts[direct,'multiple']+=int(options>1)
            counts[direct,'paths']+=count
            counts[direct,'multi_paths']+=int(count>1)
            rows.append([pos,c,i,j,direct,' '.join(map(str,left)),' '.join(map(str,right)),options,count])
            for u,v in product(left,right):
                key=(c,*sorted([u,v]))
                row=all_pairs[key]
                row['direct' if direct else 'indirect']+=1
                row['representative']+=int(chosen==key[1:])
                row['paths']+=paths(u,i)*paths(v,j)
                row['short']+=int(max(int(r['left_depth']),int(r['right_depth']))<=2)
    assert sum(r['paths'] for r in all_pairs.values())==sum(r[-1] for r in rows)
    assert sum(r['representative'] for r in all_pairs.values())==len(rows)==3174
    assert [counts[d,k] for d in (0,1) for k in ('rows','choices','multiple','paths')]==[
        3144,3841,282,1316042,30,148,9,2810]
    assert len(all_pairs)==330 and sum(not r['representative'] for r in all_pairs.values())==172
    assert len({(i,j) for _,_,i,j,d,*_ in rows if not d})==3095
    selected={(int(r['user']),int(r['left']),int(r['right'])) for r in read('meetings40')}
    assert len(selected)==12 and selected<={(c,i,j) for _,c,i,j,d,_,_,k,l in rows if d and k==l==1}
    # Enumerate paths top down independently of the per-supplier recurrence.
    origins={int(r['kernel']) for r in read('inventory38')}
    via={}
    for c in set(r[1] for r in rows):
        pending=[c]
        visits=Counter()
        while pending:
            node=pending.pop()
            if node in origins:
                visits[node]+=1
            pending.extend(users[node])
        via[c]=visits
    for _,c,i,j,*_,n in rows:
        assert n==via[c][i]*via[c][j]
    print('by direct status',sorted(counts.items()))
    print('immediate pairs, chosen, additional, short',len(all_pairs),
          sum(bool(r['representative']) for r in all_pairs.values()),
          sum(not r['representative'] for r in all_pairs.values()),
          sum(bool(r['short']) for r in all_pairs.values()))
    save(out,'routes40','line38 meeting left right direct left_inputs right_inputs combinations path_pairs',rows)
    save(out,'inputs40','meeting input1 input2 direct indirect chosen short path_pairs user name1 name2',
         [[c,u,v,r['direct'],r['indirect'],r['representative'],r['short'],r['paths'],
           nodes[c]['name'],nodes[u]['name'],nodes[v]['name']]
          for (c,u,v),r in sorted(all_pairs.items(),key=lambda item:(-item[1]['indirect'],item[0]))])


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
