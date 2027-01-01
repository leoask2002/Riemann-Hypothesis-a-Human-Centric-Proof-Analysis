"""Minimize the retained span sum under one monomorphic theorem proof per class."""
from pathlib import Path
from collections import defaultdict,Counter
import json,sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order,connected_components
from paths import ROOTS,connection,load_graph
from connections import write


def prepare(inputs,base,out,db):
    db.read_parquet(str(base/"paths.parquet")).create_view("paths")
    db.read_parquet(str(out/"peers.parquet")).create_view("d")
    info=db.sql("""select k.id,block::int b,mask::utinyint m from k join paths using(id)
               order by 1""").fetchnumpy()
    b,m=info["b"],info["m"]
    n=len(b)
    assert np.array_equal(info["id"],np.arange(n))
    roots=[db.execute("select id from k where name=?",[r]).fetchone()[0] for r in ROOTS]
    rows=db.sql("""select id,cluster,lines,min(id) over(partition by cluster) seed
                  from d where nlevels=0 order by id""").fetchnumpy()
    g=load_graph(db,n)[0]
    g.sort_indices()
    # Adding both directions to the first peer over-approximates every
    # possible alias by a path. Its components can therefore be solved separately.
    c,p=rows["id"],rows["seed"].astype(np.int32)
    extra=csr_matrix((np.ones(len(c),np.uint8),(c,p)),shape=g.shape)
    count,cc=connected_components(g+(extra+extra.T),directed=True,connection="strong")
    assert np.all(cc[c]==cc[p])
    group=cc[c]
    sizes=np.bincount(cc)
    per=np.bincount(cc[np.unique(p)])
    print("regions",len(np.unique(group)),max(sizes[group]),max(per),
          "sizes",sorted(per[per>1],reverse=True)[:16],flush=True)
    # Only edges between different original blocks inside a region matter.
    # We keep the raw endpoints as well as block IDs for all certificates.
    important=np.zeros(count,bool)
    important[group]=True
    parts=[]
    for i in range(0,n,50000):
        j=min(i+50000,n)
        lo,hi=g.indptr[i],g.indptr[j]
        a=np.repeat(np.arange(i,j,dtype=np.int32),np.diff(g.indptr[i:j+1]))
        v=g.indices[lo:hi]
        ok=important[cc[a]] & (cc[a]==cc[v]) & (b[a]!=b[v])
        parts.append(np.stack([a[ok],v[ok],g.data[lo:hi][ok]],axis=1))
    sub=np.concatenate(parts)
    assert np.all(b[sub[:,0]]>b[sub[:,1]])
    print("within-region raw links",len(sub),flush=True)
    np.savez(out/"regions.npz",b=b,group=cc,ids=c,cluster=rows["cluster"],
             lines=rows["lines"],ref=sub)
    # Independent distance check for all statement classes, polymorphic too.
    # Every path between peers must remain in their enlarged component.
    peers=db.sql("""select id,min(id) over(partition by cluster) as seed from d order by 1""").fetchnumpy()
    allc,allp=(peers[s].astype(np.int32) for s in ("id","seed"))
    expanded=csr_matrix((np.ones(len(allc),np.uint8),(allc,allp)),shape=g.shape)
    _,ec=connected_components(g+(expanded+expanded.T),directed=True,connection="strong")
    assert np.all(ec[allc]==ec[allp])
    focus=np.isin(ec,ec[allc])
    th=db.sql("select kind='theorem' as th from k order by id").fetchnumpy()["th"]
    links=[defaultdict(list),defaultdict(list)]
    for i in range(0,n,50000):
        j=min(i+50000,n)
        lo,hi=g.indptr[i],g.indptr[j]
        a=np.repeat(np.arange(i,j,dtype=np.int32),np.diff(g.indptr[i:j+1]))
        v=g.indices[lo:hi]
        ok=focus[a] & (ec[a]==ec[v])
        for u,x,f in zip(a[ok].tolist(),v[ok].tolist(),g.data[lo:hi][ok].tolist()):
            links[0][u].append(x)
            if f&2 and th[u] and th[x]: links[1][u].append(x)
    from collections import deque
    db.read_parquet(str(out/"distances.parquet")).create_view("dist")
    checks=0
    for c,p,h,t in db.sql("from dist order by c,p").fetchall():
        if not checks or c!=last:
            last=c
            breadth=[]
            for neighbors in links:
                q=deque([c])
                depth={c:0}
                while q:
                    u=q.popleft()
                    for x in neighbors.get(u,()):
                        if x not in depth:
                            q.append(x)
                            depth[x]=depth[u]+1
                breadth.append(depth)
        assert [dep.get(p,-1) for dep in breadth]==[h,t]
        checks+=1
    assert checks==236736
    print(checks,"independent comparisons",flush=True)
    return g,b,m,roots


def optimize(out):
    z=np.load(out/"regions.npz")
    b,cc,ids,cluster,cost,ref=[z[k] for k in ("b","group","ids","cluster","lines","ref")]
    cells=defaultdict(list)
    members=defaultdict(list)
    kind=dict(zip(ids.tolist(),cluster.tolist()))
    prices=dict(zip(ids.tolist(),cost.tolist()))
    succ=defaultdict(list)
    for u,c in kind.items():
        if not members[c]: cells[int(cc[u])].append(c)
        members[c].append(u)
        assert cc[u]==cc[members[c][0]]
    # All such blocks are singletons. Internal references leaving a
    # replaceable theorem are pure value references, with no type flag.
    inside=np.isin(cc,list(cells))
    assert int(inside.sum())==len(np.unique(b[inside]))==162762
    for u,v,f in ref.tolist():
        assert cc[u]==cc[v] and b[u]>b[v]
        if u in kind: assert f==2
        succ[u].append(v)
    def needs(u):
        req=set()
        todo=succ[u][:]
        while todo:
            t=todo.pop()
            if t in kind:
                req.add(kind[t])
            else:
                todo.extend(succ[t])
        return sorted(req)
    req={u:needs(u) for u in kind}
    # Schedule a class only after all the classes needed by its chosen proof.
    # Keep information about all optimal and all feasible choices, not the
    # number of orders, which would overcount assignments.
    inf=10**15
    trace=[]
    solutions=[]
    summary=Counter()
    for comp,types in sorted(cells.items()):
        types.sort()
        n=len(types)
        full=(1<<n)-1
        sets={g:1<<j for j,g in enumerate(types)}
        options=[sorted((prices[u],u,sum(sets[t] for t in req[u])) for u in members[g]) for g in types]
        price=[inf]*(full+1)
        parent={}
        price[0]=0
        for s in range(full):
            if price[s]==inf: continue
            for j,opts in enumerate(options):
                bit=1<<j
                if s&bit: continue
                for fee,u,r in opts:
                    if r&~s: continue
                    if price[s]+fee<price[s|bit]:
                        price[s|bit]=price[s]+fee
                        parent[s|bit]=(s,u)
                    break
        assert price[full]<inf
        picks={}
        s=full
        while s:
            before,u=parent[s]
            picks[kind[u]]=(u,s.bit_count())
            s=before
        suffix=[inf]*(full+1)
        suffix[full]=0
        possible=set()
        optimal=set()
        for s in reversed(range(full)):
            if price[s]==inf: continue
            for j,opts in enumerate(options):
                bit=1<<j
                if s&bit or suffix[s|bit]==inf: continue
                for fee,u,r in opts:
                    if r&~s: continue
                    right=fee+suffix[s|bit]
                    suffix[s]=min(right,suffix[s])
                    possible.add(u)
                    if price[s]+right==price[full]: optimal.add(u)
        assert price[full]==suffix[0]
        bound=sum(min(f for f,u,r in opts if not r&(1<<j)) for j,opts in enumerate(options))
        assert price[full]>=bound
        summary["regions"]+=1
        summary["multi"]+=int(n>1)
        summary["states"]+=len(price)
        summary["min_price"]+=price[full]
        summary["local_bound"]+=bound
        summary["strict"]+=int(price[full]>bound)
        if n>1:
            trace.append(dict(region=comp,classes=n,peers=sum(map(len,options)),local=bound,minimum=price[full],
                     premium=price[full]-bound,prerequisite_first=" ".join(map(str,sorted(types,key=lambda g:picks[g][1])))))
        for g in types:
            rep,sequence=picks[g]
            assert rep in optimal and all(picks[t][1]<sequence for t in req[rep])
            num=sum(u in optimal for u in members[g])
            summary["forced"]+=int(num==1)
            for u in members[g]:
                solutions.append(dict(id=u,cluster=g,region=comp,cl_order=sequence,rep=rep,
                    admitted=u in possible,optimal=u in optimal,choices=num,needs=" ".join(map(str,req[u]))))
    assert len(solutions)==162606
    rows=sorted(solutions,key=lambda r:r["id"])
    write(out/"mixed-regions.csv",trace)
    write(out/"plan.csv",rows)
    (out/"solver.json").write_text(json.dumps(dict(summary),indent=2)+"\n")
    print(summary,flush=True)
    return rows


def confirm(db,out,g,b,m,roots,rows):
    def evaluate(rows):
        c=np.asarray([r["id"] for r in rows if r["rep"]!=r["id"]],np.int32)
        p=np.asarray([r["rep"] for r in rows if r["rep"]!=r["id"]],np.int32)
        assert len(c)==len(set(c))==94880 and not np.isin(c,p).any()
        mark=np.zeros(len(m),bool)
        mark[c]=True
        flags=g.data.copy()
        for i in range(0,len(m),60000):
            j=min(i+60000,len(m))
            a=flags[g.indptr[i]:g.indptr[j]]
            a[np.repeat(mark[i:j],np.diff(g.indptr[i:j+1]))]&=np.uint8(253)
        alt=csr_matrix((flags,g.indices,g.indptr),shape=g.shape,copy=True)
        alt.eliminate_zeros()
        alt=alt+csr_matrix((np.full(len(c),2,np.uint8),(c,p)),shape=g.shape)
        assert connected_components(alt,directed=True,connection="strong",return_labels=False)==1468415
        new=np.zeros(len(m),np.uint8)
        for j,root in enumerate(roots):
            order=breadth_first_order(alt,root,return_predecessors=False)
            new[order]|=1<<j
        assert not np.any((new>0)&(m==0))
        return new
    new=evaluate(rows)
    # More conservative policy. An alias must have a supplier already seen
    # by every export reaching that alias, even for ultimately unused names.
    clients=defaultdict(list)
    for row in rows: clients[row["cluster"]].append(row)
    scopes={}
    fees=dict(db.sql("select id,lines from d").fetchall())
    for group,records in clients.items():
        mask=int(np.bitwise_or.reduce([m[r["id"]] for r in records]))
        rep=records[0]["rep"]
        if m[rep]!=mask:
            assert len(set(v["region"] for v in records))==1
            choices=[r["id"] for r in records if m[r["id"]]==mask and r["admitted"]]
            scopes[group]=min(choices,key=lambda x:(fees[x],x))
    assert scopes=={227088:241935,241874:243715}
    assert all(sum(1 for r in rows if r["region"]==clients[g][0]["region"])==len(clients[g]) for g in scopes)
    stable=[dict(row,rep=scopes.get(row["cluster"],row["rep"])) for row in rows]
    assert all(m[r["id"]]&m[r["rep"]]==m[r["id"]] for r in stable)
    assert sum(fees[r["id"]] for r in stable if r["id"]==r["rep"])==1808913
    safe=evaluate(stable)
    assert not np.any(safe&~m)
    write(out/"changed-reps.csv",[dict(cluster=k,cost_rep=clients[k][0]["rep"],
        contained_rep=v,old_cost=fees[clients[k][0]["rep"]],new_cost=fees[v]) for k,v in sorted(scopes.items())])
    import pandas as pd
    db.register("final_masks",pd.DataFrame(dict(id=np.arange(len(m),dtype=np.int32),best_plan=new,contained=safe)))
    db.sql("from final_masks order by id").write_parquet(str(out/"plan-reach.parquet"),compression="zstd")
    print("no cycles, lost from union",int(((m>0)&(new==0)).sum()),int(((m>0)&(safe==0)).sum()))


if __name__=="__main__":
    inputs,base,out=map(Path,sys.argv[1:])
    db=connection(inputs)
    g,b,m,roots=prepare(inputs,base,out,db)
    rows=optimize(out)
    confirm(db,out,g,b,m,roots,rows)
