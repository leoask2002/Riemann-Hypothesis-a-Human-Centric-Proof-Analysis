"""Draw once per predeclared stratum without loading cards, titles or method assignments."""
import random
import sqlite3
from replay_reconstruction import ROOT, segment, write

db = sqlite3.connect((ROOT/'analysis/results/rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
result=[]
for j,(depth,use) in enumerate([(d,u) for d in ('shallow','deep') for u in ('low','high')]):
    dlo,dhi = (2,8) if depth=='shallow' else (15,50)
    ulo,uhi = (1,2) if use=='low' else (15,10000000)
    pool=[r[0] for r in db.execute(
        'select id from scores join nodes using (id) where target_mask>0 and is_theorem=1 and target_distance between ? and ? and direct between ? and ? order by id',
        (dlo,dhi,ulo,uhi))]
    i=random.Random(2026112904+j).choice(pool)
    name,file,line=db.execute('select name,file,line from nodes where id=?',(i,)).fetchone()
    result.append(dict(id=i,name=name,file=file,line=line,seed=2026112904+j,depth=depth,use=use,
                       population=len(pool),source=segment(file,line,26)))
write('source-first-sample.json',result)
for x in result:
    print(x['id'],x['name'],x['source'][:2050])
