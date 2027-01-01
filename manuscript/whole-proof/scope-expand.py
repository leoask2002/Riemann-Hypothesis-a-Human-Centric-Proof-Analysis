"""Recompute distances and dominators after admitting project prefix definitions.

The frozen ordinal stays fixed. New triples follow it in (c,left,right) order.
Build count-adjusted copies of the original checkers in a temporary directory.
"""
import csv
from hashlib import sha256
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.sparse import csr_matrix
from paths import check,connection,ROOTS

HERE=Path(__file__).resolve().parent
R=HERE/"receipts"
N=1484733
OLD=4880686
TOTAL=4887207
EDGES=1441771


def compile_tool(tmp,stem,replacements):
    text=(HERE/(stem+".cpp")).read_text()
    for before,after in replacements:
        assert text.count(before)==1
        text=text.replace(before,after)
    src=tmp/(stem+".cpp")
    src.write_text(text)
    exe=tmp/stem
    subprocess.run(["g++","-std=c++17","-Wall","-Wextra","-O3",src,"-o",exe],check=True)
    return exe


def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def export(out,name,fields,data):
    file=out/(name+".csv")
    with file.open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(fields.split())
        w.writerows(data)
    return file


def run(work,z,index,out,tmp):
    db=connection(work)
    for name,folder in [("address-digest",index),("nesting-digest",z),("scope-helpers-digest",out),
                        ("scope-changes",out),("scope-digests",out)]:
        for r in rows(R/(name+".csv")):
            if name!="scope-digests" or r["file"] in ("theorem0.bin","body0.bin"):
                check(folder/r["file"],r["sha256"])
    for name,path in [("idx",index/"pairs.csv"),("base",z/"arcs.csv"),("before",z/"distances.csv"),
                      ("delta",out/"prefix-arcs.csv"),("extra",out/"prefix-pairs.csv")]:
        db.read_csv(str(path),header=True).create_view(name)
    db.sql("create table arc as select * from base union all select * from delta")
    assert db.sql("select count(*),count(distinct (c,p)),countif(c<=p) from arc").fetchone()==(EDGES,EDGES,0)
    db.sql("select * from arc order by c,p").write_csv(str(tmp/"arcs.csv"),header=True)
    db.sql("""create table ordered as
              select ordinal,c,left_id,right_id,right_to_left::int old_hops from idx join before using(ordinal)
              union all
              select 4880686+row_number() over(order by c,left_id,right_id),c,left_id,right_id,-1 from extra""")
    assert db.sql("""select count(*),min(ordinal),max(ordinal),count(distinct ordinal),
                     count(distinct(c,left_id,right_id)) from ordered""").fetchone()==(TOTAL,1,TOTAL,TOTAL,TOTAL)
    # The independent induction uses the same lexicographic queries as the BFS.
    # Derive them from the two frozen address files, verify exact membership
    # in the expanded arc set, and keep an explicit map back to stable ordinals.
    assert db.sql("""select count(*) from ordered q join arc a on q.c=a.c and q.left_id=a.p
                   join arc b on q.c=b.c and q.right_id=b.p where q.left_id<q.right_id""").fetchone()==(TOTAL,)
    db.sql("""create table lex as select row_number() over(order by c,left_id,right_id) pos,
              c,left_id,right_id,ordinal,old_hops from ordered""")
    db.sql("select pos,c,left_id,right_id from lex order by pos").write_csv(str(tmp/"queries.csv"),header=True)
    print("Checked expanded triples",TOTAL,flush=True)
    replacements=[("4880686",str(TOTAL))]
    bfs=compile_tool(tmp,"nesting-distances",replacements+[("1438979",str(EDGES))])
    verify=compile_tool(tmp,"nesting-verify",replacements)
    trees=compile_tool(tmp,"scope-trees",[("1438979",str(EDGES)),('{"theorem","body"}','{"prefix"}')])
    subprocess.run([bfs,tmp/"arcs.csv",tmp/"dist.csv"],check=True)
    subprocess.run([verify,tmp/"arcs.csv",tmp/"queries.csv",tmp/"dist.csv"],check=True)
    db.read_csv(str(tmp/"dist.csv"),header=True).create_view("dist")
    data=db.sql("""select q.ordinal::int as ordinal,q.c::int c,q.left_id::int a,q.right_id::int b,
                   old_hops,right_to_left::int hops from lex q join dist d on q.pos=d.ordinal
                   order by q.ordinal""").fetchnumpy()
    assert np.array_equal(data["ordinal"],np.arange(1,TOTAL+1))
    c,a,b,old_hops,hops=[data[k] for k in ("c","a","b","old_hops","hops")]
    assert np.all((old_hops<0)==(np.arange(TOTAL)>=OLD))
    assert not np.any((old_hops>0)&((hops<=0)|(hops>old_hops)))
    # Recreate the same sparse graph format and synthetic root as scope-inputs.
    roots=[db.execute("select id from k where name=?",[r]).fetchone()[0] for r in ROOTS]
    (tmp/"roots.txt").write_text(" ".join(map(str,roots))+"\n")
    arc=db.sql("select c,p from arc").fetchnumpy()
    csr=csr_matrix((np.ones(EDGES,np.uint8),(arc["c"],arc["p"])),shape=(N,N))
    assert csr.nnz==EDGES
    with (tmp/"prefix.bin").open("wb") as f:
        for arr in [[N,EDGES],csr.indptr,csr.indices]:
            np.asarray(arr,dtype="<i4").tofile(f)
    subprocess.run([trees,tmp],check=True)
    def tree(folder,key):
        return np.memmap(folder/(key+"0.bin"),dtype="<i4",mode="r",shape=(4,N+1))
    original=tree(out,"theorem")
    expanded=tree(tmp,"prefix")
    body=tree(out,"body")
    def inside(t,u,v):
        _,entry,size,_=t
        return (entry[u]>=0)&(entry[u]<=entry[v])&(entry[v]<entry[u]+size[u])
    def dominated(t):
        hit=t[0,c]>=0
        return np.where(hit,inside(t,c,a).astype(np.int8)+inside(t,c,b),3)
    d0=dominated(original)
    d0[OLD:]=-1
    d1=dominated(expanded)
    full=dominated(body)
    assert not np.any((original[0]>=0)&(expanded[0]<0))
    assert not np.any((expanded[0]>=0)&(body[0]<0))
    assert not np.any(((d0>=0)&(d0<d1))|(d1<full))
    # Prior comparison.csv was computed independently of this extension.
    db.read_csv(str(out/"comparison.csv"),header=True).create_view("comp")
    comp=db.sql("""select ordinal::int as id,c::int as c,left_id::int a,right_id::int b,body_count::int n,
                     coalesce(try_cast(theorem_count as int),3) previous
                     from comp order by ordinal::int""").fetchnumpy()
    changed=np.flatnonzero(d0[:OLD]!=full[:OLD])
    for x,y in [(changed+1,"id"),(c[changed],"c"),(a[changed],"a"),(b[changed],"b"),
                (full[changed],"n"),(d0[changed],"previous")]:
        assert np.array_equal(x,comp[y])
    reviewed=np.zeros(TOTAL,bool)
    for f in ("nesting-register","scope-readings"):
        reviewed[[int(r["ordinal"])-1 for r in rows(R/(f+".csv"))]]=True
    assert reviewed.sum()==5806 and not np.any(reviewed[OLD:])
    assert np.flatnonzero(reviewed&(old_hops!=hops)).tolist()==[634555] and hops[634555]==2
    assert np.count_nonzero(reviewed&(d0!=d1))==23 and not np.any(reviewed&(d1!=full))
    added=old_hops<0
    different=(old_hops!=hops)|(d0!=d1)
    summary=[]
    matrix=[]
    for label,sel in [("original",~added),("added",added),("expanded",np.ones(TOTAL,bool)),("reviewed",reviewed)]:
        count=lambda flag:int(np.count_nonzero(sel&flag))
        summary.append([label,int(sel.sum()),count(hops==0),count(hops==1),count(hops>=2),hops[sel].max(),
                        count((old_hops==0)&(hops>0)),count((old_hops>0)&(hops<old_hops)),count((d0>=0)&(d0!=d1)),
                        count((d0==3)&(d1<3)),count((d0>=0)&(d0!=full)&(d1==full)),
                        count(d1==3),count((d1<3)&(d1>full)),count(different)])
        code=(d0.astype(int)+1)*16+d1*4+full
        for q,n in enumerate(np.bincount(code[sel])):
            if n: matrix.append([label,q//16-1,(q//4)%4,q%4,n])
    print("Summary",summary,flush=True)
    export(out,"scope-expand-counts",
        "population pairs unrelated adjacent longer max_distance newly_related shortened domination_changed gained_consumer now_agree absent inflated delta_rows",summary)
    export(out,"scope-expand-matrix","population old_count prefix_count body_count pairs",matrix)
    file=export(out,"expansion","ordinal c left_id right_id old_distance prefix_distance old_count prefix_count body_count",
                ([i+1,c[i],a[i],b[i],old_hops[i],hops[i],d0[i],d1[i],full[i]] for i in np.flatnonzero(different)))
    export(out,"scope-expand-digest","file rows bytes sha256 old_vertices prefix_vertices",
           [[file.name,int(different.sum()),file.stat().st_size,sha256(file.read_bytes()).hexdigest(),
             int((original[0,:N]>=0).sum()),int((expanded[0,:N]>=0).sum())]])


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as tmp:
        run(*map(Path,sys.argv[1:]),Path(tmp))
