"""Where the proposed replacements would matter. No replacement proof is compiled."""
from pathlib import Path
import csv
import sys
import duckdb
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order

ROOTS=[1484704,1484707,1484709,1484723,1484728]


def run(inv,cov,out):
    if not __debug__:
        raise ValueError("Enable assertions")
    db=duckdb.connect()
    db.sql("set threads=4;set memory_limit='3GB'")
    for k,v in dict(k=inv/"constants",e=cov/"raw-pairs",f=out/"first-inputs").items():
        db.read_parquet(str(v.with_suffix(".parquet"))).create_view(k)
    db.read_csv(str(out/"route-added.csv"),header=True).create_view("extra")
    assert db.sql("""select count(*),countif(maximal),countif(lo=1) from f
       join extra on supplier_kernel=p and user_kernel=c""").fetchone()==(17,17,17)
    assert db.sql("""select id from k where aux_rule='self' and file='src/Main.lean'
        order by start_line""").fetchall()==[(r,) for r in ROOTS]
    exact=db.sql("""select p,c,flags from e where p in (1359663,1359839,1359889) order by p,c""").fetchall()
    assert exact==[(1359663,1359839,3),(1359663,1359889,1),(1359839,1359915,2),(1359889,1359915,2)]
    small=db.sql("""select p,c,flags from e where
        (p in (88007,88152,105158,1038783,1038779,1038782,1038785,355862,591666,1364808,1364809,1364871,1365023)
         and c in (1038944,1038783,1038779,1038782,1038785,1364809,1364871,1365034,1365145))
        or p in (1359663,1359839,1359889) or (c=1359915 and p in (1359659,1359861,1359914))""")
    small.create_view("selected")
    assert db.sql("""select count(*) from selected where p in (88007,88152,105158)
         and c=1365145 and flags&2=2""").fetchone()==(3,)
    db.sql("""select p,c,flags,a.name supplier,b.name consumer,a.file supplier_file,a.start_line,a.end_line,
        b.file user_file,b.start_line cstart,b.end_line cend from selected join k a on p=a.id
        join k b on c=b.id where a.thm_mask=31 and b.thm_mask=31 order by c,p""").write_csv(
        str(out/"input-uses.csv"),header=True)
    c,p=db.sql("select c,p from e order by c,p").fetchnumpy().values()
    ids,mask=db.sql("select id,thm_mask from k where origin='project' order by id").fetchnumpy().values()
    size=1+int(ids.max())
    expected=np.zeros(size,"u1")
    expected[ids]=mask
    def visit(active,roots=ROOTS):
        g=csr_matrix((np.ones(int(active.sum()),"u1"),p[active],
             np.r_[0,np.cumsum(np.bincount(c[active],minlength=size),dtype="i4")]),shape=(size,size))
        result=np.zeros(size,"u1")
        for i,r in enumerate(roots):
            reached=breadth_first_order(g,r,directed=True,return_predecessors=False)
            result[reached]|=1<<i
        return result
    raw=visit(np.ones(len(c),bool))
    assert np.all((expected & raw)==raw)
    assert np.count_nonzero(expected!=raw)==4920
    bc,bp=db.sql("""select a.id as c,b.id as p from k a join k b using(block)
             where a.origin='project' and a.id<>b.id""").fetchnumpy().values()
    c=np.r_[c,bc]
    p=np.r_[p,bp]
    order=np.lexsort((p,c))
    c,p=c[order],p[order]
    assert np.array_equal(expected,visit(np.ones(len(c),bool)))
    removed=(p==1359889)&(c==1359915)
    variants={"count_only":removed,
       "count_and_predicate":removed|((p==1359663)&(c==1359839)),
       "both_calls":removed|((p==1359839)&(c==1359915))}
    got=[]
    for name,m in variants.items():
        f=visit(~m)
        assert np.all((f==0)|(f==expected)) and not f[1359889]
        lost=np.where((f==0)&(expected>0))[0]
        print(name,len(lost),flush=True)
        assert np.all(expected[lost]==31)
        got.append(set(lost))
    assert got[0]<got[1]<=got[2] and 1359663 not in got[0] and 1359663 in got[1]
    assert [len(s) for s in got]==[26,27,105]
    layer=set(np.flatnonzero(visit(~removed,[1359869])))
    restored=got[0]&layer
    print("restored with layer theorem",sorted(restored))
    assert restored==set(range(1359862,1359870))
    db.sql("""select id,kind,aux_rule,name,file,start_line,end_line from k where id in
        ("""+",".join(map(str,sorted(got[2])))+") order by id").create_view("delta")
    with (out/"input-cuts.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["id","kind","aux_rule","name","file","start","end",*variants,"required_by_layer"])
        for row in db.sql("from delta order by id").fetchall():
            w.writerow([*row,*(row[0] in group for group in got),row[0] in layer])


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
