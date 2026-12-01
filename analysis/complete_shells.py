"""Integrate all-shells.i32le into the complete SQLite database and refresh exports."""
import argparse
import csv
import gzip
import json
import sqlite3
from pathlib import Path

import numpy as np
from score_graph import csv_fields, digest, shortest_shells


def integrate(out):
    off=np.load(out/"offsets.npy",mmap_mode="r")
    dest=np.load(out/"dest.npy",mmap_mode="r")
    shells=np.fromfile(out/"all-shells.i32le",dtype="<i4").reshape(-1,4)
    n=len(off)-1
    if len(shells)!=n or not np.array_equal(shells[:,0],np.diff(off)):
        raise ValueError("Shape or complete first-order comparison failed")
    if np.any(shells<0) or np.any(shells.astype(np.int64).sum(axis=1)>n-1):
        raise ValueError("Impossible unique reach")
    db=sqlite3.connect(out/"rankings.sqlite",timeout=120)
    initial=list(db.execute("SELECT * FROM distinct_shells"))
    for idx,*expected in initial:
        if not np.array_equal(shells[idx,:3],expected):
            raise ValueError(f"Leader cross-check failed: {idx}")
    sample=np.random.default_rng(20261122).choice(n,size=min(128,n),replace=False)
    for idx in sample:
        if not np.array_equal(shells[idx],shortest_shells(off,dest,idx,horizon=4)):
            raise ValueError(f"Four-order independent BFS failed: {idx}")
    base_view=db.execute("SELECT sql FROM sqlite_master WHERE name='ranked'").fetchone()[0]
    # A restart after publishing is safe. Build the scores before replacing the view.
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS all_shells(id INTEGER PRIMARY KEY,shell1 INTEGER,shell2 INTEGER,shell3 INTEGER,shell4 INTEGER,reach4 INTEGER)")
        for i in range(0,n,10000):
            chunk=shells[i:i+10000]
            arr=np.column_stack((np.arange(i,i+len(chunk)),chunk,chunk.sum(axis=1)))
            db.executemany("INSERT OR REPLACE INTO all_shells VALUES(?,?,?,?,?,?)",arr.tolist())
        if "all_shells" not in base_view:
            new=base_view.replace(" FROM nodes n",", h.shell1,h.shell2,h.shell3,h.shell4,h.reach4 FROM nodes n")
            if new==base_view:
                raise ValueError("Unexpected base view")
            db.execute("DROP VIEW ranked")
            db.execute(new+" JOIN all_shells h USING(id)")
        db.execute("CREATE INDEX IF NOT EXISTS shell_reach ON all_shells(reach4 DESC,id)")
    ids={x[0] for x in initial}
    for col in ("shell2","shell3","shell4","reach4"):
        for where in ("","WHERE is_theorem=1"):
            ids.update(v[0] for v in db.execute(f"SELECT id FROM ranked {where} ORDER BY {col} DESC,id LIMIT 40"))
    with gzip.open(out/"all-rankings.tsv.gz","wt",encoding="utf-8",newline="") as stream:
        cur=db.execute("SELECT * FROM ranked ORDER BY id")
        w=csv.writer(stream,delimiter="\t",lineterminator="\n")
        w.writerow(csv_fields(cur));w.writerows(cur)
    with (out/"leaders.csv").open("w",encoding="utf-8",newline="") as f:
        cur=db.execute(f"SELECT * FROM ranked WHERE id IN ({','.join('?' for _ in ids)}) ORDER BY heat DESC,name,file,line,id",tuple(ids))
        w=csv.writer(f);w.writerow(csv_fields(cur));w.writerows(cur)
    source=(out/"summary.json")
    report=json.loads(source.read_text())
    report.update({"unique_reach_nodes":n,"shells_max_horizon":4,"native_leader_candidates":len(ids),
                   "shells_cross_checks":{"previous_leaders":len(initial),"seeded_four_order_bfs":len(sample),"all_direct":n},
                   "shells_layer_totals":[int(x) for x in shells.sum(axis=0)],
                   "all_shells_sha256":digest(out/"all-shells.i32le")})
    check=db.execute("PRAGMA integrity_check").fetchall()
    if check!=[("ok",)]:
        raise ValueError(check)
    if db.execute("SELECT count(*) FROM ranked").fetchone()[0]!=n:
        raise ValueError("Incomplete full view")
    db.close()
    report["sqlite_integrity_check"]="ok"
    source.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps(report),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("results",type=Path)
    integrate(p.parse_args().results)
