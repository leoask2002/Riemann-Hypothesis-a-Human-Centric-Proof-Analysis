"""Sensitivity to project value references through prefix definitions."""
from collections import deque
import csv
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order
from paths import check,connection,ROOTS

R=Path(__file__).resolve().parent/"receipts"


def run(work,z,index,out):
    out.mkdir(exist_ok=True,parents=True)
    db=connection(work)
    def save(key,header,data):
        with (out/("scope-helpers-"+key+".csv")).open("w",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(header.split())
            w.writerows(data)
    for name,folder in [("address",index),("nesting",z)]:
        with (R/(name+"-digest.csv")).open() as f:
            for row in csv.DictReader(f):
                check(folder/row["file"],row["sha256"])
    for key,file in [("idx",index/"pairs.csv"),("old",z/"arcs.csv"),("dist",z/"distances.csv"),
                     ("a25",R/"nesting-register.csv"),("a26",R/"scope-readings.csv")]:
        db.read_csv(str(file),header=True).create_view(key)
    db.sql("""create table declarations as select id,kind='theorem' and aux_rule='self' as named
              from k where origin='project' and (kind='theorem' or (kind='def' and aux_rule='prefix'))""")
    assert db.sql("select count(*) from declarations d join k using(id) where kind='def'").fetchone()==(16577,)
    db.sql("""create table edge as select a.id::int c,b.id::int p,a.named src,b.named dst
              from e join declarations a on src_id=a.id join declarations b on dst_id=b.id
              where via='value'""")
    assert db.sql("select count(*) from edge where c<=p").fetchone()==(0,)
    db.sql("""create table arcs as with recursive chain(c,p,last,depth) as (
                select c,p,dst,1 from edge where src
                union
                select a.c,b.p,b.dst,a.depth+1 from chain a join edge b on a.p=b.c where not a.last)
              select c,p,min(depth)::int as depth from chain where last group by c,p""")
    db.sql("create table delta as select * from arcs anti join old using(c,p)")
    assert db.sql("select count(*) from old anti join arcs using(c,p,depth)").fetchone()==(0,)
    assert db.sql("select count(*),countif(depth>1),max(depth) from arcs").fetchone()==(1441771,15135,5)
    db.sql("""create table extra as select distinct a.c,least(a.p,b.p) left_id,greatest(a.p,b.p) right_id
              from delta a join arcs b using(c) where a.p<>b.p""")
    assert db.sql("select count(*) from extra join idx using(c,left_id,right_id)").fetchone()==(0,)
    assert db.sql("select sum(n*(n-1)//2) from (select c,count(*) n from arcs group by c)").fetchone()==(4887207,)
    rows=[]
    for label,key,query in [("arcs","delta","c,p"),("pairs","extra","c,left_id,right_id")]:
        file=out/("prefix-"+label+".csv")
        db.sql(f"select * from {key} order by {query}").write_csv(str(file),header=True)
        n,m=db.sql(f"select count(*),count(distinct c) from {key}").fetchone()
        rows.append([file.name,n,m,file.stat().st_size,sha256(file.read_bytes()).hexdigest()])
    assert [r[1:3] for r in rows]==[[2792,945],[6521,610]]
    save("digest","file added distinct_consumers bytes sha256",rows)
    db.sql("""create table reviewed as select ordinal,c,left_id,right_id,hops from a25 union all
              select ordinal,c,left_id,right_id,hops from a26""")
    assert db.sql("""select count(*),count(distinct ordinal),countif(hops!=right_to_left)
              from reviewed join idx using(ordinal,c,left_id,right_id) join dist using(ordinal)""").fetchone()==(5806,5806,0)
    assert db.sql("select p,depth from delta where c=395408").fetchall()==[(395406,2)]
    assert db.sql("""select c,p from edge where (c,p) in ((395407,395406),(395408,395407),(395409,395408),
              (396315,395409),(396315,395406)) order by all""").fetchall()==[
              (395407,395406),(395408,395407),(395409,395408),(396315,395406),(396315,395409)]
    # Reverse searches avoiding 396315. Paths from any root to the endpoint
    # cannot pass through the removed consumer.
    roots=[int(db.execute("select id from k where name=?",[name]).fetchone()[0]) for name in ROOTS]
    def make(key,remove=False):
        data=db.sql("select c,p from "+key+(" where c<>396315" if remove else "")).fetchnumpy()
        x,y=data["c"],data["p"]
        return csr_matrix((np.ones(len(x),np.uint8),(x,y)),shape=(1484733,1484733))
    def reachable(g,source):
        seen=np.zeros(g.shape[0],bool)
        seen[breadth_first_order(g,source,directed=True,return_predecessors=False)]=True
        return seen
    masks=[]
    for key in ("old","arcs"):
        g=make(key,True)
        for x in (395406,395409):
            hit=reachable(g.T.tocsr(),x)
            masks.append([key,x,sum(1<<i for i,r in enumerate(roots) if hit[r])])
    assert [r[-1] for r in masks]==[0,31,31,31]
    save("cuts","graph destination mask_without_396315",masks)
    # Recheck every previously read pair distance. Larger IDs only reference
    # smaller ones, which justifies pruning below the goal.
    g=make("arcs")
    def shortest(src,dst):
        q=deque([(src,0)])
        seen={src}
        while q:
            u,d=q.popleft()
            for v in g.indices[g.indptr[u]:g.indptr[u+1]]:
                if v==dst: return d+1
                if v>dst and v not in seen:
                    seen.add(v)
                    q.append((int(v),d+1))
        return 0
    changes=[]
    for ordinal,c,a,b,h in db.sql("select * from reviewed order by ordinal").fetchall():
        new=shortest(b,a)
        assert not h or 0<new<=h
        if new!=h: changes.append([ordinal,c,a,b,h,new])
    assert changes==[[634556,396315,395406,395409,0,2]]
    save("distances","ordinal c left_id right_id old_distance prefix_distance",changes)
    # For the 23 original domination increases, verify one partner is always
    # Fit.down_left and both inputs have a surviving root path after expansion.
    records=db.sql("""select ordinal,c,left_id,right_id from reviewed
        where c=396315 and 395406 in (left_id,right_id) order by ordinal""").fetchall()
    assert len(records)==23
    diffs=[]
    for key in ("old","arcs"):
        g=make(key,True)
        vis=np.logical_or.reduce([reachable(g,r) for r in roots])
        diffs.append([int(not vis[a])+int(not vis[b]) for _,_,a,b in records])
    assert diffs[0].count(1)==11 and diffs[0].count(2)==12
    assert all(x-y==1 for x,y in zip(*diffs))
    # When running beside the Review 26 comparison, reconcile all changed
    # reviewed ordinals and both exact domination counts.
    if (out/"comparison.csv").exists():
        with (R/"scope-changes.csv").open() as f:
            [record]=csv.DictReader(f)
        check(out/"comparison.csv",record["sha256"])
        db.read_csv(str(out/"comparison.csv"),header=True).create_view("comp")
        assert db.sql("""select ordinal,c,left_id,right_id,theorem_count::int,body_count from comp
              join reviewed using(ordinal,c,left_id,right_id) order by ordinal""").fetchall()==[
              (*row,x,y) for row,x,y in zip(records,*diffs)]
    save("focus","ordinal c left_id right_id old_count prefix_count",[ [*row,x,y] for row,x,y in zip(records,*diffs)])
    print(rows,changes)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
