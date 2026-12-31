"""Resolve the finite subset against archived evidence without counting twice."""
import json
from pathlib import Path
import sys

from paths import connection
from successors import archived,read_inputs


def run(inputs,base,prev,out,src):
    db=connection(inputs)
    read_inputs(db,base,out)
    archived(db)
    for f,v in [(out/"site-queue","q"),(out/"site-pairs","sites"),(prev/"pair-roles","old"),
                (out/"direct","d"),(out/"subjects","sub")]:
        db.read_parquet(str(f)+".parquet").create_view(v)
    for f,v in [("finite-methods","methods"),("finite-consumers","uses")]:
        db.read_csv(str(out/(f+".csv")),header=True).create_view(v)
    def one(sql):
        return db.sql(sql).fetchone()
    assert one("select count(*),count(distinct kernel),count(distinct declaration_id),countif(mask=31) from methods")== (56,56,56,56)
    assert one("""select count(*),count(distinct (producer,consumer)),countif(nearest),countif(u.matching_lines is not null)
             from uses u join methods m on u.supplier=m.kernel and u.producer=m.declaration_id
             join sub a on a.id=u.receiver and a.declaration_id=u.consumer join d on d.c=u.receiver and d.p=u.supplier""")== (68,68,56,68)
    assert one("""select count(*),count(distinct producer) from uses u join b on b.declaration_id=u.producer
                  and b.nearest_next_consumer=u.consumer where u.nearest""")== (56,56)
    db.sql("""create table extra as select u.* from uses u anti join disp using(producer,consumer)
              anti join (select * from old where membership in ('successor','example')) using(producer,consumer)
              anti join (select * from sites where membership='new') using(producer,consumer)
              where nearest""")
    assert one("""select count(*),countif(marker_test='no marker'),countif(marker_test='ambiguous suffix')
                  from extra""")== (34,8,26)
    db.sql("select * from extra order by producer").write_csv(str(out/"finite-added.csv"),header=True)
    db.sql("""create table final as select q.*,m.permutation,
              case when m.kernel is not null and q.current_scope='pending' then 'finite permutation'
                   else q.current_scope end final_scope from q left join methods m using(declaration_id)""")
    assert one("select count(*),count(distinct declaration_id),count(permutation) from final")== (761638,761638,56)
    db.sql("select * from final order by declaration_id").write_parquet(str(out/"final-queue.parquet"),compression="zstd")
    counts=dict(db.sql("select final_scope,count(*) from final group by 1 order by 1").fetchall())
    assert counts["finite permutation"]==28
    # Exclude PR8 overlaps explicitly. Only one pair is credited per method in this refinement.
    db.sql("""create table credits as
          select producer,consumer,'archive' phase from disp union all
          select producer,consumer,'application or relay' from old where membership in ('successor','example') union all
          select producer,consumer,'unique suffix' from sites where membership='new' union all
          select producer,consumer,'finite permutation' from extra""")
    assert one("select count(*)-count(distinct (producer,consumer)) from credits")== (0,)
    pairs=dict(db.sql("select phase,count(*) from credits group by 1 order by 1").fetchall())
    db.sql("select * from credits order by producer,consumer").write_parquet(str(out/"pair-credits.parquet"),compression="zstd")
    total=sum(pairs.values())
    assert total==297091
    result=dict(original_unassigned=803528,earlier_scoped=803528-sum(counts.values()),declarations=counts,
        new_declarations=757979-counts["pending"],all_scoped_previously_unassigned=803528-counts["pending"],
        pair_denominator=8197645,pairs=pairs,scoped_pairs=total,new_pairs=total-58989,pair_gap=8197645-total)
    print(result)
    (out/"final.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run(*map(Path,sys.argv[1:]))
