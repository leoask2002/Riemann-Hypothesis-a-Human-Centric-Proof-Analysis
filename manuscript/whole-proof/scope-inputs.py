"""Prepare both the full constant graph and the theorem-body projection for comparison."""
from pathlib import Path
import sys
import csv
import numpy as np
from scipy.sparse import coo_matrix
from paths import connection,ROOTS,check

R=Path(__file__).resolve().parent/"receipts"


def save(out,name,x,y,n):
    data=np.ones(len(x),dtype=np.uint8)
    csr=coo_matrix((data,(x,y)),shape=(n,n)).tocsr()
    assert csr.nnz==len(x) and csr.nnz<2**31
    with (out/(name+".bin")).open("wb") as f:
        np.asarray([n,csr.nnz],dtype="<i4").tofile(f)
        csr.indptr.astype("<i4",copy=False).tofile(f)
        csr.indices.astype("<i4",copy=False).tofile(f)
    print(name,n,len(x))


def prepare(work,z,out):
    db=connection(work)
    out.mkdir(parents=True,exist_ok=True)
    with (R/'nesting-digest.csv').open() as f:
        for r in csv.DictReader(f):
            check(z/r["file"],r["sha256"])
    n,lo,hi=db.sql("select count(*),min(id),max(id) from k").fetchone()
    assert lo==0 and n==hi+1==1484733
    names=dict(db.execute("select name,id from k where name=any(?)",[list(ROOTS)]).fetchall())
    roots=[names[k] for k in ROOTS]
    assert roots==[1484704,1484707,1484709,1484723,1484728]
    (out/"roots.txt").write_text(" ".join(map(str,roots))+"\n")
    with (R/"connections.csv").open() as f:
        connections=[r for r in csv.DictReader(f) if r["test"]=="value"]
    endpoints=lambda r:[int(r[k]) for k in ("left_kernel","right_kernel")]
    cuts={(int(r["meeting"]),p) for r in connections if r["meeting"] for p in endpoints(r) if p!=int(r["meeting"])}
    with (R/"nesting-register.csv").open() as f:
        pairs={(int(r["left_id"]),int(r["right_id"])) for r in csv.DictReader(f)}
    pairs.update(tuple(sorted(endpoints(r))) for r in connections if len(set(endpoints(r)))==2)
    for name,rows in [("meetings",cuts),("anchors",pairs)]:
        (out/(name+".txt")).write_text("".join(f"{a} {b}\n" for a,b in sorted(rows)))
    arcs=db.read_csv(str(z/'arcs.csv'),header=True).fetchnumpy()
    save(out,"theorem",arcs["c"],arcs["p"],n)
    raw=db.sql("select src_id,dst_id from e where via='value'").fetchnumpy()
    a,b=raw["src_id"],raw["dst_id"]
    assert (len(a),np.count_nonzero(a==b),np.count_nonzero(a<b))==(109360356,104,3)
    save(out,"body",a,b,n)


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    prepare(*map(Path,sys.argv[1:]))
