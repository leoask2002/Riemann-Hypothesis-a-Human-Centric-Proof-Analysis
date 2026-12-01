"""Build balanced result packages with witnessed target paths and exact overlap costs.

Usage: python build_hierarchy.py --results ../../results --work work --output output
Requires NumPy and the C# range-count helper built beside this file. See README.
"""
import argparse
import csv
import hashlib
import json
import math
import sqlite3
import subprocess
from pathlib import Path

import numpy as np


ROOTS = ['riemannHypothesis','riemannZeta_eq_zero_re','LFunction_ne_zero_of_half_lt_re',
         'LFunction_eq_zero_re','LFunction_eq_zero_re_of_isPrimitive']
HERE = Path(__file__).resolve().parent


def ints(file, values):
    np.asarray(values, dtype='<i4').tofile(file)


def expand(offsets, nodes):
    starts, widths = offsets[nodes], offsets[nodes+1] - offsets[nodes]
    if not widths.sum(): return np.empty(0, dtype=np.int64)
    return np.arange(widths.sum()) + np.repeat(starts - np.r_[0, np.cumsum(widths)[:-1]], widths)


def make_witnesses(off, dest, flags, th, roots, w):
    n = len(th)
    src = np.repeat(np.arange(n, dtype=np.int32), np.diff(off))
    ix = np.argsort(dest, kind='stable'); reverse = src[ix]
    r_off = np.r_[0,np.cumsum(np.bincount(dest,minlength=n))]
    # A package is a set of result consumers. Its support consists of theorem/lemma
    # prerequisites occurring in compiled bodies, with a pair counted at most once.
    keep = th[reverse] & ((flags[ix] & 2) != 0) & th[dest[ix]]
    pre = reverse[keep]; po = np.r_[0,np.cumsum(np.bincount(dest[ix][keep],minlength=n))]
    weight = (1 + np.floor(np.log2(1 + np.bincount(pre,minlength=n)))).astype(np.int32)
    ints(w/'premise_offsets.bin',po); ints(w/'premises.bin',pre); ints(w/'weights.bin', weight)
    distance = np.full((5,n), 127, np.int8)
    parent = np.full((5,n), -1, np.int32)
    edge_kind = np.zeros((5,n),np.uint8)
    orders = []
    for i,root in enumerate(roots):
        ds = distance[i]; frontier = np.array([root], dtype=np.int32); ds[root]=0; depth=0
        while len(frontier):
            ids = np.unique(reverse[expand(r_off,frontier)]); frontier = ids[ds[ids]==127]
            depth += 1; ds[frontier]=depth
        valid = (ds[src]!=127) & (ds[dest]!=127) & ((ds[src]-ds[dest])==1)
        which = np.flatnonzero(valid); source = src[which]; target = dest[which]
        priority = 2*((flags[which]&2)==0).astype(np.int64) + (~th[target]).astype(np.int64)
        # Raw CSR preserves increasing consumer ID; the numeric key makes the tie rule explicit.
        key=(priority*n+target)*4+flags[which].astype(np.int64)
        head = np.flatnonzero(np.r_[True,source[1:]!=source[:-1]])
        labels = np.minimum.reduceat(key,head); used=source[head]
        parent[i,used]=(labels//4)%n; edge_kind[i,used]=labels%4
        assert int((ds!=127).sum())==len(used)+1
        child_order = used[np.argsort(parent[i,used],kind='stable')]
        offset = np.r_[0,np.cumsum(np.bincount(parent[i,used],minlength=n))]
        preorder = np.empty(len(used)+1,np.int32); at=0; stack=[root]
        while stack:
            u=stack.pop(); preorder[at]=u; at+=1
            stack.extend(child_order[offset[u]:offset[u+1]][::-1].tolist())
        assert at==len(preorder) and len(np.unique(preorder))==at
        orders.append(preorder)
    return distance,parent,edge_kind,orders,pre,po,weight


def selections(a,b):
    size=b-a
    if size<5: return [[a],[b]]
    layers=[[a]]
    for k in range(1,5):
        # Nine candidates around each equal-count cut, within +/-2% of the parent.
        layers.append(sorted(set(a+round(size*(k/5 + d/200)) for d in range(-4,5))))
    return layers+[[b]]


def count_queries(order, intervals, w, exe):
    pairs=sorted(set(intervals));ints(w/'order.bin',order);ints(w/'queries.bin',pairs)
    subprocess.run([str(exe),str(w)],check=True)
    values=np.fromfile(w/'counts.bin',dtype='<i4').reshape(-1,2)
    return dict(zip(pairs,((int(v[0]),int(v[1])) for v in values)))


def plans(groups, order, w, exe):
    queries=[]; bounds={}
    for path,a,b in groups:
        bounds[path]=layers=selections(a,b);queries.append((a,b))
        for l,r in zip(layers,layers[1:]): queries.extend((x,y) for x in l for y in r if x<y)
    return bounds,count_queries(order,queries,w,exe)


def choose(layers,counts,metric):
    start,end=layers[0][0],layers[-1][0]; target_size=(end-start)/(len(layers)-1)
    # Minimize the exact replicated support, followed by squared size imbalance, then boundaries.
    best={start:(0,0,())}
    for positions in layers[1:]:
        best={v:min((state[0]+counts[(u,v)][metric],state[1]+(v-u-target_size)**2,state[2]+(v,))
                    for u,state in best.items() if u<v) for v in positions}
    return (start,)+best[end][2]


def burden(cuts,counts):
    c=counts[(cuts[0],cuts[-1])]
    return [sum(counts[(a,b)][i] for a,b in zip(cuts,cuts[1:]))-c[i] for i in (0,1)]


def grouped_burden(labels,ids,pre,po,weights):
    unique=[]
    for i in range(5): unique.append(np.unique(pre[expand(po,ids[labels[ids]==i])]))
    full=np.unique(np.concatenate(unique))
    return [sum(len(a) for a in unique)-len(full), int(sum(int(weights[a].sum()) for a in unique)-weights[full].sum())]


def common_gateway(x,y,t,parent,ds,th):
    while ds[t,x]>ds[t,y]: x=parent[t,x]
    while ds[t,y]>ds[t,x]: y=parent[t,y]
    while x!=y: x,y=parent[t,x],parent[t,y]
    while not th[x]: x=parent[t,x]
    return int(x)


def main(results,w,out,exe):
    w.mkdir(parents=True,exist_ok=True);out.mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect((results/'rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
    off=np.load(results/'offsets.npy');dest=np.load(results/'dest.npy');flags=np.load(results/'edge_kind_mask.npy')
    n=len(off)-1
    data=np.array(list(db.execute('SELECT n.id,n.is_theorem,s.target_mask,s.body_users FROM nodes n JOIN scores s USING(id) ORDER BY n.id')),dtype=np.int32)
    assert np.array_equal(data[:,0],np.arange(n))
    th=data[:,1].astype(bool); observed=data[:,2]; popularity=data[:,3]
    roots=[db.execute("select id from nodes where file='Main.lean' and name=?",(name,)).fetchone()[0] for name in ROOTS]
    ds,parent,edge_kind,orders,pre,po,weights=make_witnesses(off,dest,flags,th,roots,w)
    mask=((ds!=127).astype(np.int32)*np.array([1,2,4,8,16])[:,None]).sum(axis=0)
    assert np.array_equal(mask,observed)
    eligible=th&(mask>0);ids=np.flatnonzero(eligible);common=eligible&(mask==31)
    nearest=np.argmin(ds,axis=0).astype(np.int8); nearest[~eligible]=-1
    canonical=orders[2][common[orders[2]]]; assert len(canonical)==sum(common)
    bounds,counts=plans([('root',0,len(canonical))],canonical,w,exe)
    layers=bounds['root']; equal=tuple(round(len(canonical)*i/5) for i in range(6))
    root_cuts={'equal':equal,'overlap':choose(layers,counts,0),'weighted':choose(layers,counts,1)}
    owning={}; all_stats={}; npy={}
    for label,cut in root_cuts.items():
        owner=nearest.copy()
        for t,(a,b) in enumerate(zip(cut,cut[1:])): owner[canonical[a:b]]=t
        assert np.all(ds[owner[ids],ids]!=127) and np.all(owner[roots]==np.arange(5))
        owning[label]=owner
    for label,owner in {'nearest':nearest,**owning}.items():
        all_stats[label]={'sizes':np.bincount(owner[ids],minlength=5).tolist(),'burden':grouped_burden(owner,ids,pre,po,weights),
                          'witness_hops':int(ds[owner[ids],ids].sum())}
    metadata={}
    def info(idx):
        if idx not in metadata: metadata[idx]=db.execute('SELECT name,file,line FROM nodes WHERE id=?',(int(idx),)).fetchone()
        return metadata[idx]
    group_rows=[]; summary_rows=[]
    for method,metric in [('overlap',0),('weighted',1)]:
        owner=owning[method];ordered=[orders[t][owner[orders[t]]==t] for t in range(5)]
        order=np.concatenate(ordered); sizes=[len(a) for a in ordered]; boundaries=np.r_[0,np.cumsum(sizes)]
        groups=[(str(t+1),int(boundaries[t]),int(boundaries[t+1])) for t in range(5)]
        leaf=np.zeros(n,dtype=np.int32); gprev={}
        for level in range(1,6):
            if level<5: bnds,vals=plans(groups,order,w,exe)
            else: vals=count_queries(order,[(a,b) for _,a,b in groups],w,exe)
            nxt=[]; gcur={}; totals=np.zeros(6,dtype=np.int64)
            for path,a,b in groups:
                group=order[a:b]; t=int(path[0])-1
                g=common_gateway(group[0],group[-1],t,parent,ds,th)
                gp=gprev.get(path[:-1],roots[t])
                # Verify the witness from each child gateway to the parent gateway.
                v=g; hop=0
                while v!=gp and v!=-1: v=parent[t,v];hop+=1
                assert v==gp
                gcur[path]=g
                dmin=ds[t,group].min();near=group[ds[t,group]==dmin]
                rep=int(near[np.lexsort((near,-popularity[near]))[0]])
                support=vals[(a,b)]; bs=['']*6
                if level<5:
                    cs=bnds[path];equal=tuple(a+round((b-a)*i/5) for i in range(6)) if b-a>=5 else (a,b)
                    # Match the fixed equal cuts to the float-free rounded grid.
                    if any(x not in row for x,row in zip(equal,cs)): equal=tuple(row[len(row)//2] for row in cs)
                    uc,wc=choose(cs,vals,0),choose(cs,vals,1); cuts=(uc,wc)[metric]
                    bs=burden(equal,vals)+burden(uc,vals)+burden(wc,vals);totals+=bs
                    assert bs[2]<=bs[0] and bs[5]<=bs[1]
                    nxt.extend((path+str(i+1),left,right) for i,(left,right) in enumerate(zip(cuts,cuts[1:])))
                else: leaf[group]=int(path)
                group_rows.append([method,path,path[:-1],level,t+1,len(group),g,*info(g),gp,hop,rep,*info(rep),*support,*bs])
            if level<5: summary_rows.append([method,level,len(groups),len(nxt),*[int(x) for x in totals]])
            assert sum(b-a for _,a,b in groups)==len(ids)
            groups,gprev=nxt,gcur
        assert np.array_equal(leaf>0,eligible)
        npy[method+'_leaf']=leaf.astype(np.int32)
    np.savez_compressed(out/'assignments.npz',id=ids.astype(np.int32),target_mask=mask[ids].astype(np.uint8),nearest=nearest[ids]+1,
                        equal=owning['equal'][ids]+1,**{k:v[ids] for k,v in npy.items()})
    members=np.flatnonzero(mask)
    np.savez_compressed(out/'witness_trees.npz',id=members.astype(np.int32),parent=parent[:,members],edge_kind=edge_kind[:,members],
                        distance=ds[:,members],roots=np.array(roots,dtype=np.int32))
    with (out/'packages.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f);writer.writerow(['method','package','parent','depth','target','members','gateway_id','gateway','gateway_file','gateway_line',
            'parent_gateway','witness_hops','representative_id','representative','representative_file','representative_line','distinct_premises','weighted_premises',
            'equal_extra','equal_weighted_extra','min_extra','min_extra_weighted','weightopt_extra','weightopt_weighted_extra']);writer.writerows(group_rows)
    with (out/'levels.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f);writer.writerow(['method','parent_level','parents','children','equal_extra','equal_weighted_extra','min_extra','min_extra_weighted','weightopt_extra','weightopt_weighted_extra']);writer.writerows(summary_rows)
    sets=[eligible & ((mask&(1<<t))>0) for t in range(5)]
    stats={'target_names':ROOTS,'target_ids':roots,'union':len(ids),'outside':int((th&~eligible).sum()),'shared_all':int(common.sum()),'all_project_theorems':int(th.sum()),
           'eligibility_histogram':{str(m):int((mask[ids]==m).sum()) for m in np.unique(mask[ids])},'per_target':[int(s.sum()) for s in sets],
           'pairwise':[{'a':i+1,'b':j+1,'intersection':int((sets[i]&sets[j]).sum()),'union':int((sets[i]|sets[j]).sum())} for i in range(5) for j in range(i+1,5)],
           'full_theorem_to_theorem_body_edges':len(pre),'root_ownership':all_stats,'root_shared_core_cuts':{k:list(v) for k,v in root_cuts.items()},
           'reconstructed_closure_masks':n,'witness_target_steps':int((parent>=0).sum()),'same_gateway_by_level':{},'distinct_gateways_by_level':{}}
    for level in range(1,6):
        rows=[r for r in group_rows if r[0]=='overlap' and r[3]==level];stats['same_gateway_by_level'][str(level)]=sum(r[11]==0 for r in rows)
        stats['distinct_gateways_by_level'][str(level)]=len({r[6] for r in rows})
    (out/'summary.json').write_text(json.dumps(stats,indent=2),encoding='utf-8');print(json.dumps(stats,ensure_ascii=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--results',type=Path,required=True);p.add_argument('--work',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);p.add_argument('--exe',type=Path,default=HERE/'DistinctIntervals.exe');args=p.parse_args()
    main(args.results,args.work,args.output,args.exe.resolve())
