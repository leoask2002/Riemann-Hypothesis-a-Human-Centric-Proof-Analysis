"""Compare exact statement classes against the uncontracted kernel reference graph."""
from pathlib import Path
import json
import subprocess
import tempfile
import sys
import numpy as np
from scipy.sparse.csgraph import breadth_first_order,connected_components
from scipy.sparse import csr_matrix
from paths import ROOTS,connection,check,load_graph

HERE=Path(__file__).resolve().parent
HASH="cdac718fe43f9de457767054971c084d923133a5e8b8fb8f76cb6916ff2283a4"


def run(inputs,base,shore,out):
    db=connection(inputs)
    out.mkdir(exist_ok=True,parents=True)
    src=shore/"data/duplicates-statements.tsv.gz"
    check(src,HASH)
    db.read_parquet(str(base/"declarations.parquet")).create_view("x")
    db.read_parquet(str(base/"paths.parquet")).create_view("paths")
    db.execute("""create temp table peers as select d.cluster,d.cluster_size,d.cluster_redundant_lines,
            d.mathlib_or_core_twins,k.name,k.id::int id,k.block,k.nlevels,k.type_dag,k.value_dag,k.value_tree,
            k.refs_type,k.refs_value,k.module,k.file,k.start_line,k.end_line,d.lines,x.declaration_id,
            x.nearest_next_consumer,x.min_distance,x.own_mask
            from read_csv(?,delim='\t',header=true,quote='') d join k on d.decl=k.name
            join x on x.main_id=k.id where k.file=d.file and k.start_line=d.start_line
            and k.kind='theorem' and k.aux_rule='self' and k.in_cone and not k.shared_aux""",[str(src)])
    def one(sql):
        return db.sql(sql).fetchone()
    assert one("""select count(*),count(distinct cluster),count(distinct id),countif(nlevels=0),
             count(distinct block),count(declaration_id) from peers""")== (167248,69708,167248,162606,167248,167210)
    assert one("""select count(*) from (select cluster from peers group by 1 having min(nlevels)<>max(nlevels)
         or min(type_dag)<>max(type_dag) or min(refs_type)<>max(refs_type)
         or min(cluster_size)<>count(*) or max(cluster_size)<>count(*))""")== (0,)
    assert one("select count(*) from peers a join k b using(block) where a.id<>b.id")== (0,)
    assert one("""select count(*) from (select cluster,dst_id from peers join e on e.src_id=id
           where via='type' group by cluster,dst_id having count(*)<>max(cluster_size))""")== (0,)
    db.sql("from peers order by cluster,id").write_parquet(str(out/"peers.parquet"),compression="zstd")
    requests=db.sql("""select c.id as c,p.id as p from peers c join peers p using(cluster)
              where c.block>p.block order by 1,2""").df().to_numpy(dtype=np.int32)
    assert requests.shape==(236736,2)
    meta=db.sql("""select k.id::int id,block::int b,(kind='theorem')::utinyint th,paths.mask::int m
               from k join paths using(id) order by 1""").fetchnumpy()
    n=len(meta["b"])
    assert np.array_equal(meta["id"],np.arange(n))
    b,th,m=meta["b"],meta["th"],meta["m"]
    roots=[db.execute("select id from k where name=?",[v]).fetchone()[0] for v in ROOTS]
    g=load_graph(db,n)[0]
    g.sort_indices()
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        temp=Path(tmp)
        code=HERE/"statement-paths.cpp"
        subprocess.run(["g++","-O3","-std=c++17",str(code),"-o",str(temp/"search")],check=True)
        with (temp/"in").open("wb") as f:
            for a,t in [([n,g.nnz,len(requests)],"i4"),(b,"i4"),(th,"u1"),(g.indptr,"i4"),
                        (g.indices,"i4"),(g.data,"u1"),(requests,"i4")]:
                np.asarray(a,dtype=t).tofile(f)
        subprocess.run([str(temp/"search"),str(temp/"in"),str(temp/"dist"),str(out/"peer-routes.csv")],check=True)
        result=np.fromfile(temp/"dist","i4").reshape(-1,4)
    assert np.array_equal(result[:,:2],requests)
    import pandas as pd
    db.register("d",pd.DataFrame(result,columns=["c","p","h","t"]))
    assert np.array_equal(result[:,2]==1,np.asarray(g[requests[:,0],requests[:,1]]).ravel()!=0)
    db.sql("from d order by c,p").write_parquet(str(out/"distances.parquet"),compression="zstd")
    print(db.sql("select case when h<0 then -1 when h=1 then 1 else 2 end as route,count(*),countif(t>=0),max(h) from d group by 1 order by 1").fetchall(),flush=True)
    # Validate all reported indirect witnesses with the graph's raw endpoint flags.
    import csv
    count=0
    with (out/"peer-routes.csv").open() as f:
        for r in csv.DictReader(f):
            chain=list(map(int,r["prerequisite_to_consumer"].split()))
            assert (chain[0],chain[-1],len(chain)-1)==tuple(int(r[k]) for k in ("p","c","hops"))
            flags=np.asarray(g[chain[1:],chain[:-1]]).ravel()
            assert np.all(flags>0)
            if int(r["proof"]):
                assert np.all(flags&2) and np.all(th[chain])
            count+=1
    assert one("select countif(h>1)+countif(t>1) from d")[0]==count
    # Keep member dependencies in all other clusters, including paths which leave
    # and re-enter this class. A graph-minimal member reaches no other peer.
    db.execute("""create temp table member as
        with j as (select c,countif(h>0) nd,countif(h=1) ndirect,countif(t>0) nproof from d group by 1)
        select a.*,coalesce(j.nd,0) nd,coalesce(j.ndirect,0) ndirect,coalesce(j.nproof,0) nproof
           from peers a left join j on c=id""")
    db.execute("""create temp table choice as select cluster,
         arg_min(id,block)::int as first_rep,
         first(id order by (nd>0),lines,block)::int as cheap_rep,
         first(id order by lines,block)::int as naive_rep,
         first(id order by (ndirect>0),lines,block)::int as direct_rep,
         sum(lines)::int as total,min(lines) filter(where nd=0) kept,
         min(cluster_redundant_lines) reported,countif(nd=0) free_count
         from member group by cluster""")
    db.sql("from choice order by cluster").write_csv(str(out/"class-choice.csv"),header=True)
    print(one("""select sum(total-kept),sum(reported),countif(total-kept<>reported),
             countif(free_count>1),countif(cheap_rep<>first_rep),countif(cheap_rep<>direct_rep),
             countif(cheap_rep<>naive_rep) from choice"""),flush=True)
    # Every selected declaration is a theorem. Keep its signature and replace
    # its proof body by the chosen theorem when the statement has no universes.
    plans=db.sql("""select a.id,a.nlevels,first_rep,cheap_rep,naive_rep,direct_rep
           from member a join choice using(cluster) order by 1""").fetchnumpy()
    rows=plans["id"]
    def mask(graph):
        bits=np.zeros(n,np.uint8)
        for j,root in enumerate(roots):
            order=breadth_first_order(graph,root,return_predecessors=False)
            bits[order]|=1<<j
        return bits
    assert np.array_equal(mask(g),m)
    summary={}
    masks=dict(id=np.arange(n,dtype=np.int32),original=m)
    for plan in ["first_rep","cheap_rep","naive_rep","direct_rep"]:
        dst=plans[plan]
        change=(rows!=dst)&(plans["nlevels"]==0)
        c,p=rows[change],dst[change]
        assert len(c)==94880
        if plan=="first_rep": assert np.all(b[c]>b[p])
        affected=np.zeros(n,bool)
        affected[c]=True
        # Theorem types are identical at the level of direct references too.
        # An entry that is both a type and value reference keeps the type edge.
        vals=g.data.copy()
        for a in range(0,n,60000):
            end=min(n,a+60000)
            ix=np.repeat(affected[a:end],np.diff(g.indptr[a:end+1]))
            part=vals[g.indptr[a]:g.indptr[end]]
            part[ix]&=np.uint8(253)
        graph=csr_matrix((vals,g.indices,g.indptr),shape=g.shape,copy=True)
        graph.eliminate_zeros()
        extra=csr_matrix((np.full(len(c),2,np.uint8),(c,p)),shape=g.shape)
        graph=graph+extra
        ncc,cc=connected_components(graph,directed=True,connection="strong")
        assert np.all(cc[np.flatnonzero(np.diff(b)==0)]==cc[np.flatnonzero(np.diff(b)==0)+1])
        cycles=cc[c]==cc[p]
        bad=pd.DataFrame(dict(c=c[cycles],p=p[cycles],scc=cc[c[cycles]]))
        bad.to_csv(out/(plan+"-cycles.csv"),index=False)
        assert (ncc==1468415)==(len(bad)==0)
        if plan in ("first_rep","cheap_rep") and ncc==1468415:
            masks[plan]=mask(graph)
        summary[plan]=dict(changed=len(c),inside_cycle=len(bad),cyclic_components=int(bad.scc.nunique()),
                           merged_blocks=int(1468415-ncc))
        print(plan,summary[plan],flush=True)
        del graph,extra,vals
    db.register("scope",pd.DataFrame(masks))
    db.sql("from scope order by id").write_parquet(str(out/"reach.parquet"),compression="zstd")
    (out/"substitution.json").write_text(json.dumps(summary,indent=2)+"\n")


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
