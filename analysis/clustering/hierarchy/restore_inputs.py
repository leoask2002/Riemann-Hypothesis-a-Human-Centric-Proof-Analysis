"""Regenerate the three primary CSR arrays next to the previously published SQLite database."""
import argparse
import sqlite3
from pathlib import Path

import numpy as np


def restore(folder):
    db=sqlite3.connect((folder/'rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
    n=db.execute('select count(*) from nodes').fetchone()[0];nedges=db.execute('select count(*) from edges').fetchone()[0]
    widths=np.zeros(n,np.int64)
    for node,count in db.execute('select prerequisite,count(*) from edges group by prerequisite'):widths[node]=count
    np.save(folder/'offsets.npy',np.r_[0,np.cumsum(widths)])
    dest=np.lib.format.open_memmap(folder/'dest.npy',mode='w+',dtype=np.int32,shape=(nedges,))
    flags=np.lib.format.open_memmap(folder/'edge_kind_mask.npy',mode='w+',dtype=np.uint8,shape=(nedges,))
    cur=db.execute('select consumer,kind_mask from edges order by prerequisite,consumer');at=0
    while rows:=cur.fetchmany(100000):
        v=np.array(rows,dtype=np.int32);dest[at:at+len(v)]=v[:,0];flags[at:at+len(v)]=v[:,1];at+=len(v)
    assert at==nedges==widths.sum();dest.flush();flags.flush();db.close()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('folder',type=Path);restore(parser.parse_args().folder)
