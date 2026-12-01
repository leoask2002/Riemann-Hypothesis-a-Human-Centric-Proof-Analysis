"""Resolve concordance lines, then test directed reachability in both directions."""
import bisect
from collections import defaultdict
import json
import sqlite3
import sys
from replay_reconstruction import HERE, ROOT, lines, rows, write
sys.path.insert(0, str(ROOT/'proof-comprehension-v3/checks'))
from verify_cones import incoming
from junction_paths import find_paths

db=sqlite3.connect((ROOT/'analysis/results/rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
records=rows(HERE/'rh-junctions.csv')
by_file=defaultdict(list)
wanted={r[k].split('/src/')[-1].split('#L')[0] for r in records for k in ('source','consumer_or_second_source')}
for f,n,i,name in db.execute('select file,line,id,name from nodes'):
    if f in wanted and n is not None:
        by_file[f].append((n,i,name))
for a in by_file.values():
    a.sort()
def resolve(link):
    f,n=link.split('/src/')[-1].split('#L')
    physical=lines(f)
    n=int(n)
    options=by_file[f]
    j=bisect.bisect_right([t[0] for t in options],n)-1
    rec=options[j]
    assert rec[0]<=n
    # Show any same-line co-located declarations for manual inspection.
    ties=[t for t in options if t[0]==rec[0]]
    return dict(file=f,line=n,header=physical[rec[0]-1],ties=ties,id=rec[1],name=rec[2])

queries=defaultdict(set)
for r in records:
    a,b=[resolve(r[k]) for k in ('source','consumer_or_second_source')]
    r.update(left=a,right=b)
    for p,c in [(a['id'],b['id']),(b['id'],a['id'])]:
        queries[c].add(p)
size=db.execute('select count(*) from nodes').fetchone()[0]
starts,premises=incoming(db,size)
paths={}
for c,ps in queries.items():
    paths.update(find_paths(c,ps,starts,premises))
def with_masks(path):
    return {'ids':path,'masks':[db.execute('select kind_mask from edges where prerequisite=? and consumer=?',(x,y)).fetchone()[0] for x,y in zip(path,path[1:])]}
for r in records:
    a,b=r['left']['id'],r['right']['id']
    r['forward']=with_masks(paths[a,b])
    r['reverse']=with_masks(paths[b,a])
write('junction-routes.json',records)
for r in records:
    print(r['junction'],r['left']['name'].split('.')[-1],r['right']['name'].split('.')[-1],len(r['forward']['ids']),len(r['reverse']['ids']))
