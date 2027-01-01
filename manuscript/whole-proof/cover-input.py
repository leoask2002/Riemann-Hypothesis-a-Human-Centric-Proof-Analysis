"""Extract project block links. Check that an external path cannot return to the project."""
from pathlib import Path
import numpy as np
import sys
from paths import connection


def extract(inputs,out):
    if not __debug__: raise ValueError("Enable assertions")
    out.mkdir(exist_ok=True,parents=True)
    db=connection(inputs)
    db.sql("set threads=4; set memory_limit='5GB'")
    db.sql("""create table nodes as select id::int id, block::int b,
          (origin='project') proj,kind='theorem' th,aux_rule='self' own from k""")
    assert db.sql("""select count(*) from (select b from nodes group by b
            having min(proj)<>max(proj))""").fetchone()[0]==0
    assert db.sql("""select count(*) from (select b from nodes where proj
            group by b having count(*)>1 and bool_or(th))""").fetchone()[0]==0
    db.sql("""create table raw as select src_id::int c,dst_id::int p,n.b as v,t.b as u,
             case via when 'type' then 1 when 'value' then 2 else error('bad project label') end::utinyint f,
             n.proj as isproj from e join nodes t on dst_id=t.id join nodes n on src_id=n.id where t.proj""")
    assert db.sql("select count(*),countif(not isproj),countif(v<u) from raw").fetchone()==(20606289,0,0)
    db.sql("""create table direct as select c,p,v,u,sum(f)::utinyint as flags from raw group by all""")
    db.sql("from direct order by c,p").write_parquet(str(out/"raw-pairs.parquet"),compression="zstd")
    db.sql("drop table raw")
    counts=db.sql("""select count(*),countif(v=u),count(distinct(v,u)),count(distinct c),
                 count(distinct p) from direct""").fetchone()
    print("pairs,internal,blocks,sources,destinations",counts,flush=True)
    for kind,where in [("full",""),("proof","and flags&2<>0 and c in (select id from nodes where th) and p in (select id from nodes where th)")]:
        links=db.sql(f"""select v,u,count(*)::int n from direct where v>u {where}
                     group by v,u order by v,u desc""").fetchnumpy()
        b=links["v"].max()+1
        last=np.zeros(b,np.int32)
        np.maximum.at(last,links["u"],links["v"])
        live=(last>0).astype(np.int64)
        active=np.cumsum(live-np.bincount(last[live>0],minlength=b))
        memory=np.cumsum(live*np.arange(b)-np.bincount(last[live>0],np.where(live)[0],minlength=b))
        print(kind,len(links["u"]),active.max(),memory.max()/8e9,flush=True)
        with (out/(kind+".bin")).open("wb") as f:
            for x in ([b,len(links["v"])],np.bincount(links["v"],minlength=b),links["u"]):
                np.asarray(x,dtype="i4").tofile(f)


if __name__=="__main__":
    extract(*map(Path,sys.argv[1:]))
