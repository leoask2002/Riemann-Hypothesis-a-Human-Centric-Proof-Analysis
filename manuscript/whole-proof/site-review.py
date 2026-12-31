"""Reconcile exact source positions with the direct kernel references and previous scopes."""
from argparse import ArgumentParser
from bisect import bisect_left
import csv
import json
from pathlib import Path
from paths import connection
from successors import archived,read_inputs

HERE=Path(__file__).resolve().parent


def suffixes(db,out):
    # Reversing the full constant name with a terminating dot turns a suffix
    # at a component boundary into a prefix. Include auxiliaries and imports.
    ordered=sorted(name[::-1]+"." for name, in db.sql("select name from k").fetchall())
    with (out/"unique.csv").open("w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(["token","resolves"])
        for token, in db.sql("select distinct token from sites order by token").fetchall():
            prefix=token.removeprefix("_root_.")[::-1]+"."
            i=bisect_left(ordered,prefix)
            assert ordered[i].startswith(prefix)
            w.writerow([token,i==len(ordered)-1 or not ordered[i+1].startswith(prefix)])


def run(inputs,base,prev,out,src):
    db=connection(inputs)
    read_inputs(db,base,out)
    archived(db)
    for v,f in (("s","subjects"),("direct","direct")):
        db.read_parquet(str(out/(f+".parquet"))).create_view(v)
    for v,f in (("q","updated-queue"),("old","pair-roles")):
        db.read_parquet(str(prev/(f+".parquet"))).create_view(v)
    for v,f in (("sites","written"),("scr","screen")):
        db.read_csv(str(out/(f+".csv")),header=True).create_view(v)
    db.read_csv(str(prev/"applications.csv"),header=True).create_view("apps")
    assert db.sql("select count(*),count(distinct c),sum(total) from scr").fetchone()==(651774,651774,16134262)
    assert db.sql("select count(*) from direct").fetchone()==(16134262,)
    assert db.sql("select count(*) from (select c,p from sites anti join direct using(c,p))").fetchone()==(0,)
    assert db.sql("""select countif(not (line between start_line and end_line)),count(*)-count(distinct (c,line,column_num))
                  from sites join s on s.id=sites.c""").fetchone()==(0,0)
    assert db.sql("""select count(*) from sites join k on k.id=sites.p
                    where not ends_with('.'||k.name,'.'||regexp_replace(token,'^_root_[.]',''))""").fetchone()==(0,)
    suffixes(db,out)
    db.read_csv(str(out/"unique.csv"),header=True).create_view("unq")
    db.sql("""create table hits as select sites.*,resolves from sites join unq using(token)""")
    db.sql("""create table roles as select c,p,count(*) n,bool_or(resolves) strict_hit,
              min(line) first_hit,min(line) filter(resolves) first_strict
              from hits group by 1,2""")
    db.sql("""create table audit as select z.*,k.origin,
        s.declaration_id consumer,t.declaration_id producer,t.nearest_next_consumer=s.declaration_id successor,
        case when d.producer is not null then 'earlier'
             when o.membership in ('successor','example') then 'PR8'
             when t.nearest_next_consumer=s.declaration_id or ep.producer is not null
               then if(strict_hit,'new','ambiguous suffix')
             else 'unconfirmed' end membership
        from roles z join s on z.c=s.id join k on k.id=z.p left join s t on t.id=z.p
        left join disp d on d.producer=t.declaration_id and d.consumer=s.declaration_id
        left join pairs ep on ep.producer=t.declaration_id and ep.consumer=s.declaration_id
        left join old o on o.producer=t.declaration_id and o.consumer=s.declaration_id""")
    assert db.sql("select count(*) from roles").fetchone()==db.sql("select count(*) from audit").fetchone()
    assert db.sql("select count(*)-count(distinct (producer,consumer)) from audit where membership='new'").fetchone()==(0,)
    db.sql("select * from audit order by c,p").write_parquet(str(out/"site-pairs.parquet"),compression="zstd")
    db.sql("""create table totals as select c,count(*) inputs,countif(origin='project') project_n,
                     countif(strict_hit) anchored,countif(strict_hit and origin='project') anchored_project
                    from audit group by c""")
    db.sql("""create table screen as select scr.*,s.declaration_id,s.thm_mask,
                   coalesce(t.project_n,0) located_project,coalesce(t.anchored,0) anchored,
                   coalesce(t.anchored_project,0) anchored_project,q.updated_disposition prior_scope
          from scr join s on scr.c=s.id left join totals t using(c) left join q using(declaration_id)""")
    assert db.sql("""select count(*) from screen s left join totals t using(c)
                   where found<>coalesce(t.inputs,0) or found>total or s.anchored>found""").fetchone()==(0,)
    db.sql("select * from screen order by c").write_parquet(str(out/"theorem-screen.parquet"),compression="zstd")
    db.sql("""create table newq as select q.*,s.c theorem_id,s.total named_inputs,s.found,s.anchored,
              case when updated_disposition='pending' and total=anchored and total>0
                  then 'all direct theorem sites' else updated_disposition end current_scope
              from q left join screen s using(declaration_id)""")
    db.sql("select * from newq order by declaration_id").write_parquet(str(out/"site-queue.parquet"),compression="zstd")
    def results(query):
        r=db.execute(query)
        return [dict(zip([v[0] for v in r.description],row)) for row in r.fetchall()]
    def one(query):
        return results(query)[0]
    stats=dict(
      screen=results("""select test,count(*) n,countif(found>0) some_site,countif(anchored>0) some_strict,
                 countif(total>0 and total=found) complete,countif(total>0 and total=anchored) strict_complete
                 from screen group by 1 order by 1"""),
      references=results("""select k.origin,count(*) n,count(distinct c) consumers,
                 count(distinct p) suppliers from direct join k on p=k.id group by 1 order by 1"""),
      observed=results("""select origin,count(*) pairs,sum(n) written,countif(strict_hit) anchored_pairs,
                   count(distinct c) consumers from audit group by 1 order by 1"""),
      site_totals=one("""select count(*) written,countif(resolves) anchored,count(distinct c) consumers,
                   count(distinct p) suppliers,count(distinct (c,p)) pairs from hits"""),
      marker=results("""select marker,count(*) n,countif(resolves) anchored from hits group by 1 order by 1"""),
      consumers=results("""select least(total,2) min_inputs,count(*) n,
          countif(found>=2) two_sites,countif(anchored>=2) two_unique,
          countif(anchored_project>=2) two_project from screen group by 1 order by 1"""),
      by_export=results("""select b,count(*) theorems,sum(total) inputs,sum(found) found,sum(anchored) anchored,
                countif(anchored>=2) multi_ref from screen cross join range(5) t(b)
                where (thm_mask & (1<<b::int))<>0 group by 1 order by 1"""),
      membership=results("""select membership,count(*) pairs,countif(successor) with_successor
                              from audit where origin='project' group by 1 order by 1"""),
      queue=dict(db.sql("select current_scope,count(*) from newq group by 1 order by 1").fetchall()),
      new_multi=db.sql("select count(*) from newq where current_scope='all direct theorem sites' and anchored>=2").fetchone()[0],
      old_control=one("""select count(*) n,count(a.p) found,countif(a.strict_hit) anchored
                from apps t left join audit a on a.c=t.main_id and a.p=t.head_kernel"""))
    assert sum(stats['queue'].values())==761638
    stats["pair_gap"]=8138656-next(v["pairs"] for v in stats["membership"] if v["membership"]=="new")
    (out/"sites.json").write_text(json.dumps(stats,indent=2)+"\n")
    print(stats["queue"],stats["membership"],stats["old_control"])


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    for k in ("inputs","base","previous","out","src"):
        p.add_argument(k,type=Path)
    a=p.parse_args()
    run(a.inputs,a.base,a.previous,a.out,a.src)
