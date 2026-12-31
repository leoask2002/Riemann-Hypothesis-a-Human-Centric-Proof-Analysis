"""Reconcile literal body positions with direct dependencies and disjoint earlier credits."""
import json
from pathlib import Path
import sys
from paths import connection

HERE=Path(__file__).resolve().parent
ROOT="https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/"


def run(inputs,base,prev,sites,out,src):
    db=connection(inputs)
    for path,key in [(base/"declarations","x"),(prev/"successors","wc"),(sites/"direct","d"),
        (sites/"pair-credits","pc"),(sites/"final-queue","q"),(sites/"theorem-screen","t"),
        (sites/"site-pairs","earlier")]:
        db.read_parquet(str(path)+".parquet").create_view(key)
    for f,k in [(out/"name-positions.csv","hits"),(out/"name-screen.csv","scr"),
        (HERE/"receipts"/"route-sites.csv","r")]:
        db.read_csv(str(f),header=True).create_view(k)
    def one(q):
        return db.sql(q).fetchone()
    def rows(q):
        o=db.execute(q)
        return [dict(zip([d[0] for d in o.description],r)) for r in o.fetchall()]
    assert one("select count(*),count(distinct c),sum(candidates),sum(observed),sum(strict_n) from scr")[:3]==(661738,661738,16264720)
    db.sql("create table h as select * from hits")
    assert one("select count(*),sum(unique_suffix) from h")==one("select sum(observed),sum(strict_n) from scr")
    assert not db.sql("select c,p from h group by c,p having count(*)<>1 limit 1").fetchall()
    assert not db.sql("""select * from h anti join (select src_id c,dst_id p from e where via='value') using(c,p)
                    limit 1""").fetchall()
    assert not db.sql("""select * from h join k on p=k.id where not ends_with('.'||name,
                 '.'||regexp_replace(token,'^_root_[.]','')) limit 1""").fetchall()
    db.sql("""create table marked as select wc.producer,wc.consumer,wc.direct,wc.evidence,
              a.main_id p,b.main_id c,a.kind supplier_kind,b.kind consumer_kind,h.line,h.col,h.token,h.uses,
              h.unique_suffix,pc.phase,
              case when pc.phase is not null then 'earlier'
                   when wc.direct=0 then 'no direct'
                   when wc.direct=1 then 'type only'
                   when h.token is null then 'unlocated'
                   when h.unique_suffix=0 then 'ambiguous'
                   else 'new' end grade
              from wc join x a on a.declaration_id=producer join x b on b.declaration_id=consumer
              left join pc using(producer,consumer) left join h on h.p=a.main_id and h.c=b.main_id""")
    assert one("select count(*),count(distinct producer) from marked")== (806998,806998)
    db.sql("select * from marked order by producer").write_parquet(str(out/"archived-bodies.parquet"),compression="zstd")
    db.sql("""create table all_credits as select * from pc union all
               select producer,consumer,'literal name' from marked where grade='new'""")
    total,unique=one("select count(*),count(distinct (producer,consumer)) from all_credits")
    assert total==unique
    db.sql("select * from all_credits order by producer,consumer").write_parquet(str(out/"credits.parquet"),compression="zstd")
    # Compare methods on the same direct named theorem inputs. A prior site may
    # have been found by other means. Use the UNION and require nonempty coverage.
    db.sql("""create table combined as select c,p,h.line,h.col,h.token,h.uses,
                         coalesce(h.unique_suffix=1,false) literal,coalesce(e.strict_hit,false) marker
             from d left join h using(c,p) left join earlier e using(c,p)
             where h.p is not null or e.strict_hit""")
    db.sql("""create table census as select t.c,t.declaration_id,t.total,t.anchored,coalesce(a.repeated,0) repeated,
                 coalesce(a.literal,0) literal,coalesce(a.either_n,0) either_n,coalesce(a.marker_n,0) marker_n
                 from t left join (select c,countif(literal and uses>1) repeated,
                    countif(literal) literal,countif(literal or marker) either_n,countif(marker) marker_n
                    from combined group by 1) a using(c)""")
    assert not db.sql("select * from census where anchored<>marker_n or either_n>total limit 1").fetchall()
    db.sql("""create table nextq as select q.*,n.repeated,n.literal,n.either_n,
                  case when final_scope='pending' and n.total>0 and n.total=n.either_n
                   then 'all theorem names' else final_scope end latest_scope
                  from q left join census n using(declaration_id)""")
    assert one("select count(*),count(distinct declaration_id) from nextq")== (761638,761638)
    db.sql("select * from nextq order by declaration_id").write_parquet(str(out/"latest-queue.parquet"),compression="zstd")
    db.sql("select * from census order by c").write_parquet(str(out/"body-summary.parquet"),compression="zstd")
    db.sql("""select r.id,r.population,r.left,r.right,r.side,r.p,r.c,r.producer,r.consumer,
         r.scope marker_scope,h.line,h.col,h.token,h.uses,h.unique_suffix,r.caller
         from r left join h using(c,p) order by r.id,r.left,r.right,r.side,r.p,r.c""").write_csv(
            str(out/"route-bodies.csv"),header=True)
    db.sql("""select n.declaration_id,n.theorem_id,n.min_distance,n.named_inputs,n.anchored,n.literal,
              n.repeated,x.decl,x.nearest_next_consumer,
              ?||x.file||'#L'||x.start_line||'-L'||x.end_line as target
              from nextq n join x using(declaration_id)
              where n.latest_scope='all theorem names' and n.named_inputs>=2
              order by n.min_distance,n.declaration_id""",params=[ROOT]).write_csv(str(out/"body-multi.csv"),header=True)
    data=dict(screens=rows("""select scope,count(*) commands,sum(candidates) candidates,sum(observed) matches,
                  sum(strict_n) as strict_positions from scr group by 1 order by 1"""),
        pairs=rows("""select grade,count(*) pairs from marked group by 1 order by 1"""),
        new_by_role=rows("""select supplier_kind,consumer_kind,direct,count(*) pairs from marked
                        where grade='new' group by all order by 1,2,3"""),
        theorem_pairs=rows("""select literal,marker,count(*) n,countif(uses>1) repeated
                        from combined group by 1,2 order by 1,2"""),
        census=rows("""select count(*) theorems,sum(either_n) strict_union,countif(repeated>0) with_repetition,
              countif(total>0 and total=either_n) complete,countif(total>=2 and total=either_n) multi from census""")[0],
        previous_queue=746963,new_scope=rows("""select count(*) n,countif(named_inputs>=2) multi,
            countif(repeated>0) repeated,countif(named_inputs=literal) by_literal
            from nextq where latest_scope='all theorem names'""")[0],
        pending=one("select count(*) from nextq where latest_scope='pending'")[0],
        pair_total=8197645,pair_scoped=total,pair_new=total-297091,pair_pending=8197645-total)
    assert data['pending']+data['new_scope']['n']==746963
    print(data["new_scope"],data["pending"],data["pair_new"],data["pair_pending"])
    (out/"body.json").write_text(json.dumps(data,indent=2)+"\n")


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
