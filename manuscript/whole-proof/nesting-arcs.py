"""Rebuild the contracted graph directly from the verified release export."""
import sys
from pathlib import Path
from paths import connection


def inputs(work,out):
    out.mkdir(parents=True,exist_ok=True)
    db=connection(work)
    db.sql("""create table declarations as select id,aux_rule='self' as named
              from k where origin='project' and kind='theorem'""")
    db.sql("""create table edge as select a.id::int c,b.id::int p,a.named src,b.named dst
              from e join declarations a on src_id=a.id join declarations b on dst_id=b.id
              where via='value'""")
    db.sql("""create table arcs as with recursive chain(c,p,last,depth) as (
                select c,p,dst,1 from edge where src
                union
                select a.c,b.p,b.dst,a.depth+1 from chain a join edge b on a.p=b.c where not a.last)
              select c,p,min(depth)::int as depth from chain where last group by c,p""")
    assert db.sql("select count(*),countif(depth>1) from arcs").fetchone()==(1438979,12343)
    assert db.sql("select count(*) from declarations where named").fetchone()==(651774,)
    print("Contracted edges",db.sql("select count(*),min(least(c,p)),max(greatest(c,p)),countif(c=p) from arcs").fetchone())
    db.sql("select * from arcs order by c,p").write_csv(str(out/"arcs.csv"),header=True)


if __name__=="__main__":
    inputs(*map(Path,sys.argv[1:]))
