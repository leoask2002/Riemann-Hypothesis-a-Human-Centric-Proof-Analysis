"""Select source blocks and test every archived successor with named endpoints."""
from pathlib import Path
import duckdb
import numpy as np
import sys
HERE=Path(__file__).resolve().parent


def run(base,composition,out):
    db=duckdb.connect()
    db.execute("set threads=3")
    for v,p in [("k",base/"constants"),("x",base/"declarations"),("s",composition/"successors")]:
        db.read_parquet(str(p)+".parquet").create_view(v)
    db.read_csv(str(HERE/"receipts/route-sites.csv"),header=True).create_view("routes")
    db.sql("""create temp table keys14 as select k.id,k.block::int b,kind='theorem' th from k
        where origin='project' and aux_rule='self'""")
    assert db.sql("select count(*),count(distinct b),countif(th) from keys14").fetchone()==(804911,804910,651774)
    tags=db.sql("select b,th from keys14").fetchnumpy()
    for name in ["proof","full"]:
        visible=np.zeros(1+db.sql("select max(block) from k").fetchone()[0],np.uint8)
        visible[tags["b"] if name=="full" else tags["b"][tags["th"]]]=1
        visible.tofile(out/(name+".visible"))
    db.sql("""create table old as select producer,consumer,evidence,direct,p.main_id p,c.main_id c,a.b u,b.b v
            from s join x p on p.declaration_id=s.producer join x c on c.declaration_id=s.consumer
            left join keys14 a on p.main_id=a.id left join keys14 b on c.main_id=b.id""")
    assert db.sql("select count(*), countif(u=v),countif(u>v) from old").fetchone()==(806998,0,1348)
    db.sql("from old order by producer").write_parquet(str(out/"old.parquet"),compression="zstd")
    qs=db.sql("""select v,u from old where v is not null and u is not null union
          select b.b,a.b from routes r join keys14 a on a.id=r.p join keys14 b on b.id=r.c
          order by 1,2""").df().to_numpy(dtype=np.int32)
    with (out/"questions.bin").open("wb") as f:
        np.asarray([len(qs)],np.int32).tofile(f)
        qs.tofile(f)
    print(len(qs),"distinct block questions")


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
