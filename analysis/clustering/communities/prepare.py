"""Prepare direct theorem-to-theorem body edges from rankings.sqlite (read only)."""
import argparse
import sqlite3
from pathlib import Path
import numpy as np


def prepare(database,out):
    out.mkdir(exist_ok=True,parents=True)
    db=sqlite3.connect(database.resolve().as_uri()+"?mode=ro",uri=True)
    ids=np.fromiter((r[0] for r in db.execute("select id from nodes where is_theorem=1 order by id")),np.int32)
    lookup=np.full(db.execute("select count(*) from nodes").fetchone()[0],-1,dtype=np.int32)
    lookup[ids]=np.arange(len(ids),dtype=np.int32)
    cur=db.execute("select prerequisite,consumer from edges where kind_mask in (2,3) order by prerequisite,consumer")
    parts=[]
    while batch:=cur.fetchmany(100000):
        values=lookup[np.asarray(batch,dtype=np.int32)]
        parts.append(values[(values>=0).all(axis=1)])
    pairs=np.concatenate(parts)
    assert not np.any(pairs[:,0]==pairs[:,1])
    active=np.unique(pairs)
    full_to_active=np.full(len(ids),-1,dtype=np.int32)
    full_to_active[active]=np.arange(len(active),dtype=np.int32)
    ids.astype("<i4").tofile(out/"theorem_ids.i32")
    ids[active].astype("<i4").tofile(out/"active_ids.i32")
    full_to_active[pairs].astype("<i4").tofile(out/"directed_pairs.i32")
    print(f"{len(ids)} theorems, {len(active)} active, {len(pairs)} direct body edges",flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("database",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();prepare(a.database,a.out)
