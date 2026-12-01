"""Optimize the complete transitive prerequisite overlap through the 125-package layer."""
import argparse
import csv
import json
import sqlite3
import subprocess
from pathlib import Path

import numpy as np

from build_hierarchy import ROOTS, choose, common_gateway, count_queries, expand, ints, selections


def solve(groups,order,w,exe):
    requests=[]; items=[len(groups)]
    for path,a,b in groups:
        layers=selections(a,b);cuts=sorted({x for row in layers for x in row}); loc={x:i for i,x in enumerate(cuts)}
        queries=sorted({(a,b)}|{(x,y) for l,r in zip(layers,layers[1:]) for x in l for y in r if x<y})
        items.extend([len(cuts),*cuts,len(queries)])
        for x,y in queries: items.extend([loc[x],loc[y]])
        requests.append((path,layers,queries))
    ints(w/'order.bin',order);ints(w/'trans_requests.bin',items);subprocess.run([str(exe),str(w)],check=True)
    values=iter(np.fromfile(w/'trans_counts.bin',dtype='<i4').tolist()); result={}
    for path,layers,queries in requests:
        sweep,hist=next(values),next(values);result[path]=(layers,{q:(next(values),0) for q in queries},sweep,hist)
    assert next(values,None) is None
    return result


def main(results,w,out,exe,localexe):
    src=np.load(out/'witness_trees.npz'); assign=np.load(out/'assignments.npz'); ids=assign['id'];active=src['id'];roots=src['roots'];
    off=np.load(results/'offsets.npy');dest=np.load(results/'dest.npy');n=len(off)-1
    ints(w/'full_off.bin',off);ints(w/'full_dest.bin',dest)
    member=np.zeros(n,np.uint8);member[ids]=1;member.tofile(w/'members.u8')
    include=np.zeros(n,np.uint8);include[active]=1;include.tofile(w/'union.u8')
    parent=np.full((5,n),-1,np.int32);parent[:,active]=src['parent'];ds=np.full((5,n),127,np.int8);ds[:,active]=src['distance'];
    owner=np.zeros(n,np.int8);owner[ids]=assign['overlap_leaf']//10000
    ordered=[]
    for t,root in enumerate(roots):
        used=np.flatnonzero(parent[t]>=0);child=used[np.argsort(parent[t,used],kind='stable')];offset=np.r_[0,np.cumsum(np.bincount(parent[t,used],minlength=n))]
        stack=[root];order=[]
        while stack:
            u=stack.pop()
            if owner[u]==t+1:order.append(u)
            stack.extend(child[offset[u]:offset[u+1]][::-1].tolist())
        ordered.append(np.array(order,np.int32))
    order=np.concatenate(ordered);bound=np.r_[0,np.cumsum([len(a) for a in ordered])];groups=[(str(i+1),bound[i],bound[i+1]) for i in range(5)]
    assert np.array_equal(np.sort(order),ids)
    stats=json.loads((out/'summary.json').read_text()); rows=[]; leaf=np.zeros(n,np.int32);checks=[];parents={};metric_rows=[]
    db=sqlite3.connect((results/'rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True);cache={}
    def info(u):
        if u not in cache:cache[u]=db.execute('select name,file,line from nodes where id=?',(int(u),)).fetchone()
        return cache[u]
    for level in range(1,3):
        options=solve(groups,order,w,exe);new=[];next_parents={};sumstats=np.zeros(6,dtype=np.int64)
        local_ranges=[q for layers,vals,sweeps,hist in options.values() for q in vals]
        direct=count_queries(order,local_ranges,w,localexe)
        for path,a,b in groups:
            layers,trans,sweeps,hist=options[path];t=int(path[0])-1
            if level==1:assert trans[(a,b)][0]==stats['per_target'][t]
            equal=tuple(row[len(row)//2] for row in layers)
            unbounded=choose(layers,trans,0); local=choose(layers,direct,0)
            def excess(cuts,d):return sum(d[(x,y)][0] for x,y in zip(cuts,cuts[1:]))-d[(a,b)][0]
            metrics=[excess(c,d) for d in (trans,direct) for c in (equal,local,unbounded)]
            sumstats+=metrics
            assert metrics[2]<=min(metrics[0:2]) and metrics[4]<=min(metrics[3],metrics[5]);
            if level==1: checks.append((path,a,b,trans[(a,b)][0]))
            for i,(l,r) in enumerate(zip(unbounded,unbounded[1:])):
                code=path+str(i+1);g=common_gateway(order[l],order[r-1],t,parent,ds,member)
                par=parents.get(path,roots[t]);u=g;hops=0
                while u!=par and u!=-1:u=parent[t,u];hops+=1
                assert u==par
                rows.append((code,path,level+1,t+1,int(r-l),g,*info(g),int(par),hops,trans[(l,r)][0],direct[(l,r)][0],sweeps,hist))
                next_parents[code]=g;new.append((code,l,r));leaf[order[l:r]]=int(code)
                if (level==1 and i==2) or (level==2 and i==1 and path[-1]=='3'):checks.append((code,l,r,trans[(l,r)][0]))
        metric_rows.append([level,len(groups),len(new),*sumstats.tolist()]);groups=new;parents=next_parents
    # Independent unbounded BFS with a different representation for fifteen selected groups.
    srcidx=np.repeat(np.arange(n,dtype=np.int32),np.diff(off));perm=np.argsort(dest,kind='stable');rev=srcidx[perm];r_off=np.r_[0,np.cumsum(np.bincount(dest,minlength=n))];
    for code,left,right,expected in checks:
        curr=order[left:right];seen=np.zeros(n,bool);seen[curr]=True
        while len(curr):
            candidates=np.unique(rev[expand(r_off,curr)]);curr=candidates[~seen[candidates]];seen[curr]=True
        assert int(np.count_nonzero(seen[ids]))==expected,code
    np.savez_compressed(out/'transitive_assignments.npz',id=ids,package=leaf[ids]);
    with (out/'transitive_packages.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f);writer.writerow(['package','parent','depth','target','members','gateway_id','gateway','gateway_file','gateway_line','parent_gateway','witness_hops','full_transitive_result_count','direct_body_result_premises','fixed_point_sweeps','observed_tile_patterns']);writer.writerows(rows)
    with (out/'transitive_levels.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f);writer.writerow(['parent_depth','parents','children','transitive_extra_equal','transitive_extra_directopt','transitive_extra_transopt','direct_extra_equal','direct_extra_directopt','direct_extra_transopt']);writer.writerows(metric_rows)
    report={'levels':metric_rows,'independent_full_BFS_checks':len(checks),'fixed_point_sweeps':sorted({r[-2] for r in rows}),
            'five_target_transitive_excess':sum(stats['per_target'])-stats['union'],'members':len(ids),'distinct_leaf_assignments':len(np.unique(leaf[ids]))}
    (out/'transitive_summary.json').write_text(json.dumps(report,indent=2),encoding='utf-8'); print(report)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--results',type=Path,required=True);p.add_argument('--work',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    d=Path(__file__).resolve().parent;p.add_argument('--exe',type=Path,default=d/'TransitiveIntervals.exe');p.add_argument('--localexe',type=Path,default=d/'DistinctIntervals.exe');a=p.parse_args()
    main(a.results,a.work,a.output,a.exe.absolute(),a.localexe.absolute())
