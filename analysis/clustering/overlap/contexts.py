"""Exact theorem context classes and directed, body-only inputs for similarity joins."""
import argparse
import csv
import json
import sqlite3
from pathlib import Path
from array import array

import numpy as np


def make_contexts(ids, row, token, size, out, direction):
    # Sort each context by token ID. Stable IDs are assigned by first theorem in ascending ID order.
    perm = np.lexsort((token, row))
    token, row = token[perm], row[perm]
    offsets = np.r_[0, np.cumsum(np.bincount(row, minlength=size))]
    counts = np.bincount(token, minlength=size)
    assert (row[1:] != row[:-1]).sum() + 1 == np.count_nonzero(np.diff(offsets))
    groups = {b'': 0}
    values = [b'']
    identity = np.zeros(len(ids), np.int32)
    for ordinal, node in enumerate(ids):
        value = token[offsets[node]:offsets[node+1]].tobytes()
        gid = groups.get(value)
        if gid is None:
            gid = len(values)
            groups[value] = gid
            values.append(value)
        identity[ordinal] = gid
    multiplicity = np.bincount(identity, minlength=len(values))
    exact = int(sum(int(n) * (int(n)-1)//2 for n in multiplicity[1:]))
    with (out / (direction + '.bin')).open('wb') as f:
        for x in values:
            f.write((len(x)//4).to_bytes(4,'little'))
            f.write(x)
    counts.astype('<i4').tofile(out/(direction+'-df.i32'))
    multiplicity.astype('<i4').tofile(out/(direction+'-sizes.i32'))
    print(direction, len(values), exact, 'max', counts.max(), flush=True)
    summary = {'nonempty_context_classes':len(values)-1, 'no_evidence':int(multiplicity[0]),
        'nonempty_nodes':int(len(ids)-multiplicity[0]),'identical_nonempty_context_pairs':exact,
        'repeated_nonempty_classes':int(np.count_nonzero(multiplicity[1:]>1)),
        'nodes_in_repeated_nonempty_classes':int(multiplicity[1:][multiplicity[1:]>1].sum()),
        'singleton_context_nodes':int(np.count_nonzero(np.diff(offsets)[ids]==1)),
        'multi_premise_or_user_nodes':int(np.count_nonzero(np.diff(offsets)[ids]>=2)),
        'largest_class_size':int(multiplicity[1:].max()),'max_context_size':int(np.diff(offsets).max()),
        'exact_multi_token_pairs':sum(int(n)*(int(n)-1)//2 for v,n in zip(values[1:],multiplicity[1:]) if len(v)>=8)}
    return identity, summary


def run(src, out):
    out.mkdir(parents=True,exist_ok=True)
    db = sqlite3.connect((src/'rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
    ids = np.fromiter((r[0] for r in db.execute('select id from nodes where is_theorem=1 order by id')), dtype=np.int32)
    size=db.execute('select count(*) from nodes').fetchone()[0]
    eligible=np.zeros(size, dtype=bool)
    eligible[ids]=True
    consumers, prerequisites=array('i'),array('i')
    if all((src/f).is_file() for f in ('dest.npy','edge_kind_mask.npy','offsets.npy')):
        dest=np.load(src/'dest.npy',mmap_mode='r')
        flags=np.load(src/'edge_kind_mask.npy',mmap_mode='r')
        offsets=np.load(src/'offsets.npy')
        assert len(offsets)==size+1
        for start in range(0,size,20000):
            stop=min(size,start+20000)
            lower,upper=offsets[start],offsets[stop]
            u=np.repeat(np.arange(start,stop,dtype=np.int32),np.diff(offsets[start:stop+1]))
            v=dest[lower:upper]
            keep=eligible[u]&eligible[v]&((flags[lower:upper]&2)!=0)
            prerequisites.frombytes(u[keep].tobytes())
            consumers.frombytes(v[keep].tobytes())
    else:
        query="""select e.prerequisite,e.consumer from edges e join nodes a on a.id=e.prerequisite
                 join nodes b on b.id=e.consumer where a.is_theorem=1 and b.is_theorem=1 and (e.kind_mask&2)<>0"""
        cursor=db.execute(query)
        while True:
            batch=cursor.fetchmany(50000)
            if not batch: break
            arr=np.asarray(batch,dtype=np.int32)
            prerequisites.frombytes(arr[:,0].tobytes());consumers.frombytes(arr[:,1].tobytes())
    pre=np.frombuffer(prerequisites,dtype=np.int32)
    user=np.frombuffer(consumers,dtype=np.int32)
    assert len(pre)==len(user) and not np.any(pre==user)
    summary={'theorems':len(ids),'edges':len(pre)}
    a,summary['premises']=make_contexts(ids,user,pre,size,out,'premises')
    b,summary['users']=make_contexts(ids,pre,user,size,out,'users')
    ids.astype('<i4').tofile(out/'theta-ids.i32')
    with (out/'theorem-context.tsv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['node_id','premise_class','user_class'])
        w.writerows(zip(ids,a,b))
    (out/'counts.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary),flush=True)
    db.close()


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('results',type=Path);p.add_argument('output',type=Path)
    args=p.parse_args();run(args.results,args.output)
