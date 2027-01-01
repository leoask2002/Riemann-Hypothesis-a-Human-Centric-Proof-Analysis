"""Check stronger nonidentifiability controls after imposing all the recovered labels."""
from pathlib import Path
import csv
import hashlib
import sys
import runpy
import numpy as np
import pandas as pd


def stress(db,out,c,p,ff,needed,intact,dist,check):
    # Hold every body edge fixed. Only interchange shortcuts already bypassed
    # via two uncut body edges through a common intermediate. Insist on slack
    # relative to the first-parent test for both new shortcuts.
    mask=(ff==1)&~needed&intact&(dist[p]<=dist[c])
    fixed=(ff&2!=0)&intact
    db.register("movable",pd.DataFrame(dict(pos=np.flatnonzero(mask),c=c[mask],p=p[mask])))
    db.register("fixed17",pd.DataFrame(dict(c=c[fixed],p=p[fixed])))
    candidates=db.sql("""select m.pos,min(a.p) as via from movable m
        join fixed17 a on a.c=m.c join fixed17 b on b.c=a.p and b.p=m.p
        group by m.pos order by via,m.pos""").fetchall()
    print("bypass candidates",len(candidates),flush=True)
    # Only store occupancy for the consumers which can change.
    ids=np.array([pos for pos,_ in candidates],int)
    active=(ff>0)&np.isin(c,c[ids])
    taken=set(zip(c[active].tolist(),p[active].tolist()))
    pending=[]
    current=None
    switches=[]
    for i,v in candidates:
        if v!=current:
            current,pending=v,[]
        for j in reversed(pending[-128:]):
            if (p[j]==c[i] or p[i]==c[j] or dist[p[j]]>dist[c[i]] or dist[p[i]]>dist[c[j]]
                    or (c[i],p[j]) in taken or (c[j],p[i]) in taken):
                continue
            pending.remove(j)
            switches.append((v,i,j))
            taken.add((c[i],p[j]))
            taken.add((c[j],p[i]))
            break
        else:
            pending.append(i)
    print("independent switches",len(switches),flush=True)
    assert len(candidates)==510855 and len(switches)==1851
    before=p.copy()
    with (out/"route-switches.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["via","c1","p1","c2","p2"])
        for v,i,j in switches:
            w.writerow([v,c[i],p[i],c[j],p[j]])
            p[i],p[j]=p[j],p[i]
    changed=p!=before
    assert changed.sum()==2*len(switches) and np.all(ff[changed]==1)
    assert np.array_equal(np.sort(p[changed]),np.sort(before[changed]))
    assert np.all(c[changed]!=p[changed])
    # Sort within consumer for the original FIFO test. The check in env-models
    # uses the unmodified pair lookup only when recording witnesses.
    idx=np.lexsort((p,c))
    p[:]=p[idx]
    intact[:]=intact[idx]
    altered=ff[idx]
    live=altered>0
    keys=c[live].astype("i8")*1063440+p[live]
    assert np.all(np.diff(keys)>0)
    check(altered,False,sorted_again=True)
    return dict(candidates=len(candidates),independent=len(switches),symmetric_difference=4*len(switches),
        active_sha256=hashlib.sha256(np.stack([c[live],p[live],altered[live]],axis=1).astype('<i4').tobytes()).hexdigest())


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    runpy.run_path(str(Path(__file__).with_name("env-models.py")))["run"](*map(Path,sys.argv[1:]),stress=stress)
