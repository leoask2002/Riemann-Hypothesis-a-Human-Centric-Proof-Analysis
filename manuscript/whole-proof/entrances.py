"""Single-reference cuts at archived successors, without treating a cut as a proof gap."""
from pathlib import Path
import json
import sys
import numpy as np
import pandas as pd
from scipy.sparse.csgraph import connected_components,breadth_first_order
from paths import ROOTS,connection,load_graph
from connections import read,write

HERE=Path(__file__).resolve().parent
ROOT="https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/"


def run(inputs,base,prev,last,out):
    db=connection(inputs)
    out.mkdir(exist_ok=True,parents=True)
    for file,tag in [(base/"declarations","x"),(base/"paths","paths"),(prev/"successors","w"),
                     (last/"credits","pr"),(last/"queue","q")]:
        db.read_parquet(str(file)+".parquet").create_view(tag)
    meta=db.sql("select id,block::int b,mask::tinyint m from k join paths using(id) order by 1").fetchnumpy()
    b,m=meta["b"],meta["m"]
    n=len(b)
    assert np.array_equal(meta["id"],np.arange(n))
    assert np.all(m>=0)
    roots=[db.execute("select id from k where name=?",[v]).fetchone()[0] for v in ROOTS]
    nb=int(b.max())+1
    g=load_graph(db,n)[0]
    # All members of each block connect both ways. Equality of component
    # counts then proves no path from a block can leave and return.
    count,cc=connected_components(g,directed=True,connection="strong")
    print(count,len(np.unique(b)),flush=True)
    assert count==len(np.unique(b))
    mask=np.zeros(nb,np.int8)
    np.bitwise_or.at(mask,b,m)
    assert np.array_equal(mask[b],m)
    del cc
    f=db.sql("""select w.producer,w.consumer,p.main_id::int p,c.main_id::int c,w.direct,
         p.start_line p_start,p.end_line p_end,p.file_id p_file,c.start_line c_start,
         c.end_line c_end,c.file_id c_file,pr.phase
         from w join x p on w.producer=p.declaration_id join x c on w.consumer=c.declaration_id
         left join pr using(producer,consumer) where direct>0 order by 1""").df()
    assert len(f)==776886 and f.producer.is_unique
    p,c=f.p.to_numpy(),f.c.to_numpy()
    assert (p!=c).all()
    assert not f[["p","c","p_start","p_end","c_start","c_end"]].isna().any().any()
    raw=np.asarray(g[c,p]).ravel()
    assert np.array_equal(raw&3,f.direct.to_numpy())
    assert np.all((m[c]&m[p])==m[c])
    assert np.all(m[c]>0)
    same=b[p]==b[c]
    assert np.all((raw[same]&16)==16) and np.all((raw[~same]&28)==0)
    # For each export and for their union, count incoming ordered pairs
    # external to each block. A pair with two flags is counted once.
    deg=np.zeros((6,nb),np.int32)
    # Keep concrete alternate entries for individual reviewer checks.
    entry=np.full((6,2,nb),-1,np.int32)
    for a in range(0,n,45000):
        z=min(a+45000,n)
        lo,hi=g.indptr[a],g.indptr[z]
        src=np.repeat(np.arange(a,z,dtype=np.int32),np.diff(g.indptr[a:z+1]))
        dst=g.indices[lo:hi]
        keep=(b[src]!=b[dst]) & (m[src]>0)
        ix=np.flatnonzero(keep).astype(np.int32)
        kind=m[src[ix]]
        dest=b[dst[ix]]
        assert np.all((mask[dest]&kind)==kind)
        # Keep two distinct incoming slot indices when available.
        for j in range(6):
            good=(kind>0) if j==5 else (kind&(1<<j)!=0)
            col=dest[good]
            val=ix[good]+lo
            deg[j]+=np.bincount(col,minlength=nb).astype(np.int32)
            for h in range(2):
                take=(entry[j,h,col]<0)
                np.maximum.at(entry[j,h],col[take],val[take])
                rest=val!=entry[j,h,col]
                val,col=val[rest],col[rest]
        del src,dst,ix
    assert np.all((entry[:,0]>=0)==(deg>=1)) and np.all((entry[:,1]>=0)==(deg>=2))
    assert np.all(entry[:,0][deg>=2]!=entry[:,1][deg>=2])
    # Expand beyond the archived successor forest. A loss on any export
    # must appear at its sole entrance, including auxiliary and imported nodes.
    cutsets=[]
    for j in range(5):
        idx=np.flatnonzero((deg[j]==1)&(np.arange(nb)!=b[roots[j]]))
        t=entry[j,0,idx]
        caller=np.searchsorted(g.indptr,t,side="right")-1
        assert np.all((m[caller]&(1<<j))!=0) and np.all(b[g.indices[t]]==idx)
        cutsets.append(pd.DataFrame(dict(c=caller.astype(np.int32),p=g.indices[t],
                       flags=g.data[t],lost=1<<j,block=idx.astype(np.int32))))
    db.register("cutsets",pd.concat(cutsets,ignore_index=True))
    db.execute("""create temp table cuts as with d as (
       select c,p,flags,block,bit_or(lost) as lost_mask from cutsets group by all)
       select d.*,paths.mask p_mask,paths.mask=lost_mask as exclusive,
         xp.declaration_id producer,xc.declaration_id consumer,
         kp.origin p_origin,kc.origin c_origin
       from d join paths on paths.id=p join k kp on kp.id=p join k kc on kc.id=c
       left join x xp on xp.main_id=p left join x xc on xc.main_id=c""")
    assert db.sql("select count(*)=count(distinct (p,c)) from cuts").fetchone()[0]
    assert db.sql("select countif(exclusive) from cuts").fetchone()[0]==int(
        ((deg[5]==1)&~np.isin(np.arange(nb),b[roots])).sum())
    for j in range(5):
        assert not db.sql(f"""select count(*) from cuts join paths on paths.id=cuts.p
            where lost_mask&{1<<j}<>0 and c is distinct from consumer_{1<<j}""").fetchone()[0]
    db.sql("from cuts order by p,c").write_parquet(str(out/"all-cuts.parquet"),compression="zstd")
    f["p_mask"]=m[p]
    f["c_mask"]=m[c]
    f["block"]=b[p]
    f["same_block"]=same
    lost=np.zeros(len(p),np.uint8)
    for j in range(6):
        rootblocks=b[roots] if j==5 else [b[roots[j]]]
        source=(m[c]>0) if j==5 else ((m[c]&(1<<j))!=0)
        reach=(m[p]>0) if j==5 else ((m[p]&(1<<j))!=0)
        enters=deg[j,b[p]]
        exported=np.isin(b[p],rootblocks)
        assert np.all((exported|(enters>0))==reach)
        disconnect=source & ~same & ~exported & (enters==1)
        if j<5:
            lost|=disconnect.astype(np.uint8)<<j
        else:
            assert np.array_equal(disconnect,lost==m[p])
        label=str(1<<j) if j<5 else "union"
        f["entries_"+label]=enters
        choice=entry[j,0,b[p]]
        # Skip the deleted pair if it is the first entry.
        i=np.maximum(choice,0)
        use2=(g.indptr[c]<=i)&(i<g.indptr[c+1])&(g.indices[i]==p)
        alt=np.where(use2,entry[j,1,b[p]],choice)
        assert np.all((alt>=0)[reach & ~exported & ~disconnect])
        assert np.all(alt[disconnect]==-1)
        if j==5:
            t=np.maximum(0,alt)
            ac=np.searchsorted(g.indptr,t,side='right')-1
            ap=g.indices[t]
            ok=alt>=0
            assert not np.any((c==ac)&(ap==p)&ok)
            assert np.all((b[ap[ok]]==b[p[ok]]) & (b[ac[ok]]!=b[p[ok]]))
            f["other_consumer"]=np.where(ok,ac,-1).astype(np.int32)
            f["other_input"]=np.where(ok,ap,-1).astype(np.int32)
            f["other_mask"]=np.where(ok,m[ac],0).astype(np.uint8)
    f["lost_mask"]=lost
    f["exclusive"]=lost==m[p]
    assert not np.any(lost&~m[c])
    db.register("f",f)
    db.sql("from f order by producer").write_parquet(str(out/"entrances.parquet"),compression="zstd")
    print(db.sql("select direct,exclusive,count(*),countif(phase is null) from f group by all order by 1,2").fetchall(),flush=True)
    summary=dict(component_count=count,named_pairs=len(f),same_block=int(same.sum()),
                 exclusive=int(f.exclusive.sum()),partial=int(((lost>0)&~f.exclusive).sum()),
                 alternate=int((lost==0).sum()))
    for tag in ["1","2","4","8","16"]:
        bit=int(tag)
        disagree=db.sql(f"""select count(*) from f join paths on f.p=paths.id
                   where (lost_mask&{bit})<>0 and consumer_{tag} is distinct from f.c""").fetchone()[0]
        assert disagree==0
        summary[tag]=dict(seen=int(((m[c]&bit)!=0).sum()),lost=int(((lost&bit)!=0).sum()))
    def records(sql):
        frame=db.sql(sql).df()
        return frame.to_dict("records")
    assert not db.sql("""select count(*) from f left join cuts t using(c,p)
                  where coalesce(t.lost_mask,0)<>f.lost_mask""").fetchone()[0]
    summary["all_cuts"]=records("""select t.exclusive,t.p_origin,t.c_origin,count(*) n,
               countif(t.producer is not null and t.consumer is not null) old_names,
               count(f.p) recorded_successor from cuts t left join f using(c,p)
               group by all order by 1,2,3""")
    summary["strata"]=records("""select direct,exclusive,count(*) n,countif(phase is null) new_pairs,
                     countif(host_scope='pending') entering_declarations
                     from f left join q on q.declaration_id=f.producer group by all order by 1,2""")
    (out/"entrances.json").write_text(json.dumps(summary,indent=2)+"\n")
    # Compare five predictions with actual searches after deleting one reference.
    # The CSR array is restored between searches, preserving other experiments.
    rt=read(HERE/"receipts"/"priorities.csv")
    trials=[]
    for key in ("G31","G08","G13","G14","G17"):
        row=next(r for r in rt if r["id"]==key)
        a1,a2=int(row["left"]),int(row["right"])
        x1,x2=[db.execute("select main_id from x where declaration_id=?",[a]).fetchone()[0] for a in (a1,a2)]
        assert g[x2,x1]&2
        slot=g.indptr[x2]+np.searchsorted(g.indices[g.indptr[x2]:g.indptr[x2+1]],x1)
        assert g.indices[slot]==x1 and b[x1]!=b[x2]
        if key=="G31":
            incoming=g[:,b==b[x1]].tocoo()
            members=np.flatnonzero(b==b[x1])
            db.register("inbounds",pd.DataFrame(dict(caller=incoming.row,used=members[incoming.col],flags=incoming.data,outside=b[incoming.row]!=b[x1])))
            assert db.sql("select count(*) from inbounds where outside").fetchone()[0]==6
            db.sql("""select i.*,k.name,k.file,k.start_line,k.end_line,paths.mask
                  from inbounds i join k on k.id=i.caller join paths using(id)
                  where mask>0 and i.outside
                  order by caller,used""").write_csv(str(out/"g31-entries.csv"),header=True)
        pred=sum(1<<j for j in range(5) if m[x2]&(1<<j) and deg[j,b[x1]]==1 and b[roots[j]]!=b[x1])
        g.indices[slot]=x2
        try:
            # Replacing a removed edge by a self-loop cannot create new paths.
            for j,r in enumerate(roots):
                order=breadth_first_order(g,r,return_predecessors=False)
                assert (x1 not in order)==bool(pred&(1<<j))
                hit=np.zeros(n,bool)
                hit[order]=True
                lostcount=int(((m&(1<<j))!=0).sum()-hit.sum())
                assert (lostcount>0)==bool(pred&(1<<j))
                trials.append(dict(operation=key,producer=a1,consumer=a2,p=x1,c=x2,
                      export=1<<j,entering=deg[j,b[x1]],predicted=int(bool(pred&(1<<j))),lost=lostcount))
        finally:
            g.indices[slot]=x1
    write(out/"entrance-cuts.csv",trials)
    print(trials[::5],flush=True)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
