"""Recover the three sorted adjacency arrays directly from the complete SQLite download.

Run with: python analysis/clustering/restore_graph_arrays.py /path/to/rankings.sqlite OUTPUT_DIRECTORY
"""
import argparse
import hashlib
import json
import sqlite3
from pathlib import Path

import numpy as np


def restore(database, output):
    output.mkdir(exist_ok=True, parents=True)
    names=['offsets.npy','dest.npy','edge_kind_mask.npy']
    if any((output/name).exists() for name in names):
        raise FileExistsError('Choose an output directory without existing graph arrays.')
    with sqlite3.connect(database.resolve().as_uri()+'?mode=ro',uri=True) as db:
        lo,hi,n=db.execute('SELECT min(id),max(id),count(*) FROM nodes').fetchone()
        if (lo,hi,n)!=(0,1063439,1063440):
            raise ValueError('The inventory does not match the pinned declaration graph.')
        total=db.execute('SELECT count(*) FROM edges').fetchone()[0]
        if total!=10944946:
            raise ValueError('Unexpected release edge count')
        out=np.lib.format.open_memmap(output/'dest.npy',mode='w+',dtype=np.int32,shape=(total,))
        roles=np.lib.format.open_memmap(output/'edge_kind_mask.npy',mode='w+',dtype=np.uint8,shape=(total,))
        degree=np.zeros(n,dtype=np.int64); pos=0
        cursor=db.execute('SELECT prerequisite,consumer,kind_mask FROM edges ORDER BY prerequisite,consumer')
        while rows:=cursor.fetchmany(75000):
            arr=np.asarray(rows,dtype=np.int32); ends=pos+len(arr)
            ids,counts=np.unique(arr[:,0],return_counts=True);degree[ids]+=counts
            out[pos:ends]=arr[:,1];roles[pos:ends]=arr[:,2];pos=ends
        if pos!=total or degree.sum()!=total: raise ValueError('Edge count mismatch')
        np.save(output/'offsets.npy',np.r_[0,np.cumsum(degree)])
        out.flush();roles.flush();del out,roles
    checks={}
    for name in names:
        with (output/name).open('rb') as stream: checks[name]=hashlib.file_digest(stream,'sha256').hexdigest()
    return checks


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('database',type=Path);p.add_argument('output',type=Path)
    args=p.parse_args();print(json.dumps(restore(args.database,args.output)))
