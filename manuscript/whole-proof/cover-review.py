"""Reconcile raw and source-level transitive reductions, preserving the archive."""
from pathlib import Path
import json,sys
import duckdb
import numpy as np
import pandas as pd

HERE=Path(__file__).resolve().parent


def restore(db,out,kind):
    read=lambda suf,t="i4":np.fromfile(out/(kind+"."+suf),dtype=t)
    a=read("bin")
    n,m=a[:2]
    v=np.repeat(np.arange(n,dtype="i4"),a[2:n+2])
    u=a[n+2:]
    via,num=read("out").reshape(-1,2).T
    alt=read("alt","u2")
    assert len(u)==len(v)==len(via)==len(alt)==m
    assert np.all((num==0)==(alt==0)) and np.all((via<0)==(num==0)) and np.all(alt>=num)
    assert (m,int(np.count_nonzero(alt==0)),int(alt.sum()),int(num.sum()))=={
         "proof":(3022595,2176993,2385596,1849616),"full":(13994041,3005432,128111694,31134609)}[kind]
    vis=read("visible","u1").astype(bool)
    def save(name,frame):
        tag=kind+name
        path=out/(tag+".parquet")
        db.register("frame",frame)
        db.sql("from frame").write_parquet(str(path),compression="zstd")
        db.unregister("frame")
        db.read_parquet(str(path)).create_view(tag)
    save("_blocks",pd.DataFrame(dict(v=v,u=u,via=via,heads=num.astype("u2"),other=alt)))
    t,p,d,w=read("routes").reshape(-1,4).T
    assert np.all(vis[p]) and np.all(t>=w) and np.all(w>=p)
    assert np.all((d==1)==(w==p)) and not np.any(vis[w] & (d>1))
    save("_paths",pd.DataFrame(dict(v=t,u=p,d=d,w=w,named=vis[t])))
    save("_answers",pd.DataFrame(read("matches").reshape(-1,5),columns=["v","u","tops","first_top","dist"]))
    # Each maximal input has a path. The next step reaches the same endpoint
    # in exactly one fewer hop, so the local checks certify the entire expansion.
    assert db.sql(f"""select count(*) from {kind}_paths p
        anti join {kind}_blocks b on p.v=b.v and p.w=b.u""").fetchone()==(0,)
    assert db.sql(f"""select count(*) from {kind}_paths p
        anti join {kind}_paths b on p.w=b.v and p.u=b.u and p.d=b.d+1 where p.d>1""").fetchone()==(0,)
    print(kind,"route checks passed",flush=True)


def run(base,previous,out):
    if not __debug__: raise ValueError("Enable assertions")
    db=duckdb.connect()
    db.sql("set threads=4;set memory_limit='5GB'")
    for v,p in [("k",base/"constants"),("x",base/"declarations"),("q",previous/"queue"),
        ("prior",previous/"credits"),("old",out/"old"),("raw",out/"raw-pairs")]:
        db.read_parquet(str(p)+".parquet").create_view(v)
    db.read_csv(str(HERE/"receipts/route-sites.csv"),header=True).create_view("r")
    db.read_csv(str(HERE/"receipts/statement-anchors.csv"),header=True).create_view("aa")
    for form in ("full","proof"): restore(db,out,form)
    def one(sql):return db.sql(sql).fetchone()
    def many(sql):return db.sql(sql).fetchall()
    def csv(name,sql): db.sql(sql).write_csv(str(out/(name+".csv")),header=True)
    def parquet(name,sql):db.sql(sql).write_parquet(str(out/(name+".parquet")),compression="zstd")
    db.sql("""create table owners as select block::int b,min(id)::int kernel,count(*) n,
            bool_or(kind='theorem') th from k where origin='project' and aux_rule='self' group by block""")
    assert one("select count(*),sum(n),countif(n>1),countif(th) from owners")== (804910,804911,1,651774)
    db.sql("""create table deg as with s as
        (select v,count(*) inputs,countif(d>1) hidden,max(d) longest from full_paths where named group by v),
         t as (select v,count(*) proofs,countif(d>1) indirect,max(d) depth from proof_paths where named group by v)
         select b,kernel,n,th,coalesce(inputs,0) inputs,coalesce(hidden,0) hidden,coalesce(longest,0) longest,
         coalesce(proofs,0) proofs,coalesce(indirect,0) indirect,coalesce(depth,0) depth from owners
         left join s on b=s.v left join t on b=t.v""")
    assert one("select sum(inputs),sum(proofs),sum(proofs) filter(not th) from deg")== (2022995,1158587,0)
    parquet("degrees","from deg order by b")
    db.sql("""create table details as select o.*,a.tops,a.first_top,a.dist,
        b.other,b.heads,b.via,t.tops as proof_tops,t.first_top as proof_top,t.dist as proof_dist,
        pb.other as proof_other,q.statement_scope,pr.phase,du.n supplier_count,dv.n user_count,
        dv.inputs,dv.proofs from old o left join full_answers a using(v,u)
         left join full_blocks b using(v,u) left join proof_answers t using(v,u)
         left join proof_blocks pb using(v,u)
         left join q on q.declaration_id=o.producer
         left join prior pr on pr.producer=o.producer and pr.consumer=o.consumer
         left join deg du on du.b=o.u left join deg dv on dv.b=o.v""")
    print(one("select count(*),count(distinct producer),count(tops),countif(tops>0),countif(tops>0 and phase is null),countif(tops>0 and statement_scope='pending'),countif(tops>0 and (supplier_count>1 or user_count>1)) from details"))
    print(many("""select evidence,count(*),count(tops),countif(tops>0),countif(dist>0),countif(tops>1),
          countif(tops>0 and phase is null),countif(tops>0 and statement_scope='pending')
          from details group by all order by 1"""))
    print(many("select * from deg where n>1"))
    print(one("""select countif(inputs=0),countif(inputs=1),countif(inputs>=2),countif(hidden>0),max(inputs),max(longest),
        countif(th and proofs=0),countif(th and proofs=1),countif(proofs>=2),countif(indirect>0),max(proofs),max(depth) from deg"""))
    parquet("details","from details order by producer")
    csv("cover-routes","""select r.id,r.population,r.side,r.p,r.c,pk.block as u,ck.block as v,
        a.tops,a.first_top,a.dist,b.other,b.heads,pa.tops proof_tops,pa.dist proof_dist,cb.other proof_other,
        dv.inputs,dv.proofs from r join k pk on pk.id=r.p join k ck on ck.id=r.c
        left join full_answers a on a.v=ck.block and a.u=pk.block left join full_blocks b on b.v=ck.block and b.u=pk.block
        left join proof_answers pa on pa.v=ck.block and pa.u=pk.block
        left join proof_blocks cb on cb.v=ck.block and cb.u=pk.block left join deg dv on dv.b=ck.block
        order by 1,3,4,5""")
    csv("cover-sites","""select aa.pool,aa.id,aa.location,aa.kernel,d.b,d.n,d.th,d.inputs,d.hidden,
         d.longest,d.proofs,d.indirect,d.depth from aa join deg d on aa.kernel=d.kernel
         order by 1,2,3,4""")
    csv("cover-distribution","""select th,inputs,proofs,count(*) clients,countif(hidden>0) via_hidden,
        countif(indirect>0) via_theorem_helpers from deg group by all order by 1,2,3""")


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
