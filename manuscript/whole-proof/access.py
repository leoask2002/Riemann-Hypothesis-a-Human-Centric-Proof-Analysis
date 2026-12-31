"""First and reverse inventories. Keep a declaration iff an export can still reach it."""
from ctypes import CDLL,c_int,c_uint64
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
from numpy.ctypeslib import ndpointer
from scipy.sparse.csgraph import breadth_first_order
from paths import connection,load_graph,ROOTS
from connections import read,write

HERE=Path(__file__).resolve().parent
ROOT="https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/"


def inspect(base,src,db,out):
    chapters=read(base/"history-junctions.csv")
    f={j["id"]:set() for j in chapters}
    b={j["id"]:{int(v["id"]) for v in json.loads(j["anchors"])} for j in chapters}
    for r in read(base/"history-anchors.csv"):
        if r["id"] in f:
            f[r["id"]].add(int(r["declaration_id"]))
    assert len(f)==34 and all(f.values()) and all(b.values())
    gaps=[j["id"] for j in chapters if j["status"]=="open"]
    diff=[j for j in f if f[j]!=b[j]]
    assert (len(diff),len(gaps))==(11,6)
    ops={j:set() for j in "G08 G13 G14 G17 G31".split()}
    for r in read(base/"history-anchors.csv"):
        if r["id"] in ops:
            ops[r["id"]].add(int(r["declaration_id"]))
    assert all(len(v)==2 for v in ops.values())
    tests={j+".F":s for j,s in f.items()}
    tests.update({j+".B":b[j] for j in diff})
    tests.update(ops)
    for name,part in [("F",f),("B",b)]:
        tests["six."+name]=set.union(*(part[j] for j in gaps))
    tests["five"]=set.union(*ops.values())
    tests["eleven"]=tests["six.B"]|tests["six.F"]|tests["five"]
    tests["all"]=set.union(*f.values(),*b.values())
    ids=set.union(*tests.values())
    db.read_parquet(str(base/"declarations.parquet")).create_view("x")
    db.read_parquet(str(base/"paths.parquet")).create_view("paths")
    sql=f"""select x.declaration_id,x.main_id,x.name,x.file,x.start_line,x.end_line,x.own_mask,
        y.declaration_id,y.main_id,y.name,y.file,y.start_line,y.end_line,
        d.consumer_1,d.consumer_2,d.consumer_4,d.consumer_8,d.consumer_16
        from x left join x y on x.nearest_next_consumer=y.declaration_id
        join paths d on d.id=x.main_id
        where x.declaration_id in {tuple(sorted(ids))} and x.comparison='agree'
        and (x.nearest_next_consumer=-1 or y.comparison='agree')"""
    facts={}; kernel={}
    def span(file,a,z):
        data=(src/file).read_bytes()
        lines=data.split(b"\n")
        assert 1<=a<=z<=len(lines)-int(not lines[-1])
        return ROOT+file+f"#L{a}-L{z}",sha256(data).hexdigest()
    for i,k,name,file,a,z,mask,c,l,user,path,u,v,*nexts in db.execute(sql).fetchall():
        kernel[i]=k
        url,digest=span(file,a,z)
        dest,hash2=span(path,u,v) if c is not None else ("","")
        facts[i]=dict(declaration_id=i,kernel=k,target=name,span=url,mask=mask,sha256=digest,
                      next_id=c,next_kernel=l,nearest_user=user,next_span=dest,next_sha256=hash2,
                      next_on_a_bfs_path=(l in nexts if l is not None else None))
    assert set(facts)==ids
    anchors=[]
    for j in f:
        for i in sorted(f[j]|b[j]):
            anchors.append(dict(junction=j,forward=int(i in f[j]),backward=int(i in b[j]),**facts[i]))
    assert (len(anchors),sum(r["forward"] for r in anchors),sum(r["backward"] for r in anchors))==(109,72,102)
    write(out/"crosswalk.csv",anchors)
    return {j:{kernel[i] for i in selected} for j,selected in tests.items()},gaps,diff


def native(folder):
    ptr=lambda t:ndpointer(dtype=t,ndim=1,flags="C_CONTIGUOUS")
    lib=folder/"access.so"
    subprocess.run(["g++","-std=c++17","-O3","-shared","-fPIC",str(HERE/"access.cpp"),"-o",str(lib)],check=True)
    fn=CDLL(str(lib)).propagate
    fn.argtypes=[c_int,ptr(np.int32),ptr(np.int32),c_int,c_uint64,ptr(np.uint64),ptr(np.uint64)]
    fn.restype=c_int
    return fn


def run(inputs,src,base,last,out):
    db=connection(inputs)
    out.mkdir(exist_ok=True,parents=True)
    tests,gaps,diff=inspect(base,src,db,out)
    db.read_parquet(str(last/"latest-queue.parquet")).create_view("q")
    q=db.sql("""select x.declaration_id,x.main_id from x join q using(declaration_id)
               where latest_scope='pending' and x.main_id is not null order by 1""").fetchnumpy()
    assert db.sql("select count(*) from q where latest_scope='pending'").fetchone()==(738528,)
    ids=q["main_id"]
    assert len(ids)==len(np.unique(ids))==736351
    masks=db.sql("select mask from paths order by id").fetchnumpy()["mask"]
    n=len(masks)
    assert n==1484733
    graph,*_=load_graph(db,n)
    block=np.zeros(n,np.uint64)
    assert len(tests)<63
    bits={test:np.uint64(1 << k) for k,test in enumerate(tests)}
    control=np.uint64(1<<len(bits))
    init=int(control)*2-1
    for name,s in tests.items():
        block[list(s)] |= bits[name]
    seen=np.empty_like(block)
    survivors=np.zeros_like(block)
    union=masks>0
    table=[]

    def record(mask,basehit):
        loss=~seen
        for name,s in tests.items():
            missing=basehit & ((loss & bits[name])!=0)
            assert missing[list(s)].sum()==basehit[list(s)].sum()
            table.append(dict(test=name,export=mask,bit=int(bits[name]),removed=len(s),
                              on_route=int(basehit[list(s)].sum()),lost_including_removed=int(missing.sum()),
                              pending_lost=int(missing[ids].sum()),kernels=" ".join(map(str,sorted(s)))))
        return loss & np.where(basehit,control-np.uint64(1),np.uint64(0))

    with tempfile.TemporaryDirectory() as tmp:
        step=native(Path(tmp))
        for m,root in enumerate(ROOTS):
            weight=1<<m
            key=db.execute("select id from k where name=?",[root]).fetchone()[0]
            passes=step(n,graph.indptr,graph.indices,key,init,block,seen)
            print(root,passes,flush=True)
            hit=(masks&weight)!=0
            assert np.array_equal((seen&control)!=0,hit)
            assert not np.any(seen&block)
            assert not seen[~hit].any()
            # Check an independent ordinary BFS on a different deletion per export.
            check=["J03.F","J27.F","six.B","eleven","five"][m]
            keep=np.flatnonzero((block&bits[check])==0)
            expected=np.zeros(n,bool)
            if key in keep:
                g=graph[keep][:,keep]
                order=breadth_first_order(g,np.searchsorted(keep,key),return_predecessors=False)
                expected[keep[order]]=True
                del g
            assert np.array_equal((seen&bits[check])!=0,expected)
            survivors |= seen
            q[f"lost_{weight}"]=record(weight,hit)[ids]
    seen=survivors
    lost=record("union",union)
    q["lost_union"]=lost[ids]
    write(out/"access.csv",table)
    s={}
    for suffix in ["F","B"]:
        count=np.zeros(n,np.uint8)
        for j in gaps:
            count+=((lost&bits[j+"."+suffix])!=0)
        joint=(lost & bits["six."+suffix])!=0
        assert np.all(joint[count>0])
        s[suffix]={"hits_among_six":np.bincount(count[ids],minlength=7).tolist(),
                   "joint_only":int(((count==0)&joint)[ids].sum())}
    for key in ["eleven","all"]:
        s[key]=int(((lost[ids]&bits[key])!=0).sum())
    for j in diff:
        a=(q["lost_union"]&bits[j+".F"])!=0
        b=(q["lost_union"]&bits[j+".B"])!=0
        s[j]=dict(F_only=int((a & ~b).sum()),B_only=int((b & ~a).sum()),both=int((a & b).sum()))
    import pandas as pd
    df=pd.DataFrame(q)
    db.register("result",df)
    db.sql("select * from result order by 1").write_parquet(str(out/"pending-access.parquet"))
    (out/"overlap.json").write_text(json.dumps(s,indent=2)+"\n")
    print(s)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
