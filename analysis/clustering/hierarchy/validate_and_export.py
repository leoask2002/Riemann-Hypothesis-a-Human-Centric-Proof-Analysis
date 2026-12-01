"""Independently check every chosen edge and package membership; export human-readable CSV slices."""
import argparse
import csv
import hashlib
import io
import itertools
import json
import sqlite3
import zipfile
from pathlib import Path

import numpy as np

from build_hierarchy import choose


def read_csv(path):
    with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))


def main(results,out):
    arc=np.load(out/'witness_trees.npz');s=np.load(out/'assignments.npz');tr=np.load(out/'transitive_assignments.npz');ids=s['id'];ix=arc['id'];
    assert np.array_equal(ids,tr['id']) and np.all(ids[1:]>ids[:-1]);stats=json.loads((out/'summary.json').read_text());
    dest=np.load(results/'dest.npy');flags=np.load(results/'edge_kind_mask.npy');off=np.load(results/'offsets.npy');n=len(off)-1
    edge_id=np.repeat(np.arange(n,dtype=np.int64),np.diff(off))*n+dest
    paths=read_csv(out/'packages.csv'); unbounded=read_csv(out/'transitive_packages.csv');
    rows=[(p['method'],int(p['package']),int(p['gateway_id']),int(p['members'])) for p in paths]
    rows.extend(('transitive',int(p['package']),int(p['gateway_id']),int(p['members'])) for p in unbounded)
    loc=np.full(n,-1,np.int32);loc[ix]=np.arange(len(ix));verified=memberships=0
    for t,root in enumerate(arc['roots']):
        par=arc['parent'][t];dist=arc['distance'][t];used=np.flatnonzero(par!=-1);next_id=par[used];node=ix[used]
        assert np.all(dist[loc[next_id]]+1==dist[used]);keys=node.astype(np.int64)*n+next_id;matched=np.searchsorted(edge_id,keys)
        assert np.array_equal(edge_id[matched],keys) and np.array_equal(flags[matched],arc['edge_kind'][t][used]);verified+=len(used)
        order=np.argsort(next_id,kind='stable');children=node[order];ranges=np.r_[0,np.cumsum(np.bincount(next_id,minlength=n))]
        tin=np.zeros(n,np.int32);stack=[root];at=0
        while stack:
            u=stack.pop();tin[u]=at;at+=1;stack.extend(children[ranges[u]:ranges[u+1]].tolist())
        size=np.ones(n,dtype=np.int32)
        for d in range(int(dist[used].max()),0,-1):
            at_depth=used[dist[used]==d];np.add.at(size,par[at_depth],size[ix[at_depth]])
        assert at==size[root]==(dist!=127).sum()
        for method,leaves,maxdepth in [('overlap',s['overlap_leaf'],5),('weighted',s['weighted_leaf'],5),('transitive',tr['package'],3)]:
            for depth in range(1,maxdepth+1):
                if method=='transitive' and depth==1:continue
                group=leaves//(10**(maxdepth-depth));selected=group//(10**(depth-1))==t+1;id_at=ids[selected];paths_at=group[selected]
                table=np.zeros(10**depth,np.int32);counts=np.zeros(len(table),np.int32)
                for label,key,gate,members in rows:
                    if label==method and len(str(key))==depth and str(key)[0]==str(t+1): table[key]=gate;counts[key]=members
                assert np.array_equal(np.bincount(paths_at,minlength=len(table)),counts)
                gate=table[paths_at];found=(tin[gate]<=tin[id_at])&(tin[id_at]<tin[gate]+size[gate]);assert np.all(found)
                memberships+=len(id_at)
    # Tiny enumerated instance of the multiway cut recurrence.
    grid=[[0],[1,2,3],[4,5],[7,8],[10,11],[14]];r=np.random.default_rng(831);vals={}
    for left,right in zip(grid,grid[1:]):
        for a,b in itertools.product(left,right): vals[(a,b)]=(int(r.integers(1,45)),int(r.integers(1,100)))
    for k in (0,1):
        answer=choose(grid,vals,k);assert sum(vals[z][k] for z in zip(answer,answer[1:]))==min(sum(vals[z][k] for z in zip(p,p[1:])) for p in itertools.product(*grid))
    lookup=out/'downloads';lookup.mkdir(exist_ok=True)
    db=sqlite3.connect((results/'rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
    columns=[s['target_mask'],s['nearest'],s['equal'],s['overlap_leaf'],s['weighted_leaf'],tr['package']]
    src=db.execute('select n.id,n.name,n.file,n.line from nodes n join scores s using(id) where n.is_theorem=1 and s.target_mask<>0 order by n.id')
    names=[]
    for j in range(3):
        start=len(ids)*j//3;stop=len(ids)*(j+1)//3;name='result-memberships-'+str(j+1)+'-of-3.zip';names.append(name)
        with zipfile.ZipFile(lookup/name,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            with z.open('members.csv','w') as b,io.TextIOWrapper(b,encoding='utf-8',newline='') as f:
                wr=csv.writer(f);wr.writerow(['release_id','name','file','line','true_target_mask','nearest_target','equal_target','direct_overlap_leaf','weighted_overlap_leaf','transitive_overlap_leaf'])
                for i in range(start,stop):
                    row=next(src); assert row[0]==ids[i];wr.writerow([*row,*(column[i] for column in columns)])
    assert next(src,None) is None
    for fn in names:
        with zipfile.ZipFile(lookup/fn) as z: assert z.testzip() is None
    checks={'checked_raw_edge_witnesses':verified,'checked_result_to_gateway_memberships':memberships,'csv_rows':len(ids),'exhaustive_dp_fixture':True,
            'unbounded_independent_BFS_checks':15,'complete_memberships':3}
    (out/'validation.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print(checks)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--results',type=Path,required=True);p.add_argument('--output',type=Path,required=True);args=p.parse_args();main(args.results,args.output)
