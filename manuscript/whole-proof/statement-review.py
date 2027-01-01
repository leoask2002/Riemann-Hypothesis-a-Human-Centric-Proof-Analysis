"""Classify the choices and junctions. Never count an inferred archive pair."""
from pathlib import Path
import duckdb,sys,json

HERE=Path(__file__).resolve().parent


def run(base,last,out):
    if not __debug__: raise ValueError("enable assertions")
    db=duckdb.connect()
    db.execute("set threads=3; set memory_limit='4GB'")
    for path,tag in [(base/"declarations","x"),(base/"constants","k"),(last/"queue","q"),(last/"credits","prior"),
           (last/"entrances","z"),(out/"peers","d"),(out/"reach","reach"),(out/"plan-reach","best"),
           (out/"distances","pair")]:
        db.read_parquet(str(path)+".parquet").create_view(tag)
    for path,tag in [(out/"plan","plan"),(out/"class-choice","choice"),(out/"changed-reps","changed"),
           (HERE/"receipts/crosswalk","cw"),(base/"anchor-spans","anchors"),(HERE/"receipts/wider-targets","wider")]:
        db.read_csv(str(path)+".csv",header=True).create_view(tag)
    def one(sql): return db.sql(sql).fetchone()
    def rows(sql): return db.sql(sql).df().to_dict("records")
    def csv(name,sql): db.sql(sql).write_csv(str(out/(name+".csv")),header=True)
    def parquet(name,sql): db.sql(sql).write_parquet(str(out/(name+".parquet")),compression="zstd")
    db.execute("""create temp table al as select p.*,d.name,d.file,d.start_line,d.end_line,d.lines,d.declaration_id,
      d.nearest_next_consumer,d.nlevels,d.value_dag,d.min_distance,d.own_mask,d.cluster_size,q.lattice_scope,
      prior.phase,r.original,r.first_rep,b.best_plan,b.contained,coalesce(ch.contained_rep,p.rep) safe_rep
      from plan p join d using(id,cluster) join reach r using(id) join best b using(id)
      left join q on q.declaration_id=d.declaration_id left join changed ch on ch.cluster=p.cluster
      left join prior on prior.producer=d.declaration_id and prior.consumer=d.nearest_next_consumer""")
    assert one("""select count(*),count(distinct id),countif(optimal),countif(admitted),countif(id=rep),
          countif(optimal and choices=1),countif(not admitted and optimal),countif(lattice_scope='pending'),
          countif(declaration_id is null),sum(lines) from al""")== (162606,162606,85069,116709,67726,55410,0,38775,37,2389568)
    assert one("""select count(*),countif(h<0),countif(h=1),countif(h>1),countif(h<>t),
              max(h),countif(h>0 and t<0) from pair""")== (236736,187559,46262,2915,1,6,1)
    assert one("select c,p,h,t from pair where h<>t")== (410323,408774,3,-1)
    assert one("""select sum(total-kept),sum(reported),countif(total-kept<>reported),
        countif(free_count>1) from choice""")== (604980,606362,82,27528)
    assert one("""with by_direct as (select cluster,min(lines) filter
            (where id not in (select c from pair where h=1)) direct_fee, min(nlevels) nl from d group by cluster)
           select countif(total-direct_fee<>reported),countif(direct_fee<>kept),
           sum(kept) filter(where nl=0) from choice join by_direct using(cluster)""")== (0,82,1808905)
    assert db.sql("""select p,c from pair join al on al.id=pair.c
                  where al.rep=al.id and h>0 order by p""").fetchall()==[(76743,815003),(561018,561908)]
    csv("chosen-routes","""select cluster,region,id,name,file,start_line,end_line,lines,needs,rep,
        safe_rep,admitted,optimal,choices,original,best_plan,contained from al where cluster in
         (76743,279375,560717,561018,229300,229495,227088,241874,613237,613238,613239)
         order by cluster,id""")
    csv("price-differences","""select cluster,total,reported,kept,total-kept as all_paths,first_rep,cheap_rep,
           free_count from choice where total-kept<>reported order by cluster""")
    csv("peer-omissions","""select d.cluster,d.id,d.name,d.file,d.start_line,d.end_line,d.nlevels,
          a.rep,a.admitted,a.optimal from d left join al a using(id,cluster) where d.declaration_id is null order by 1,2""")
    csv("proof-options","""select admitted,optimal,choices=1 single_optimum,id=rep selected,
           count(*) n,countif(value_dag=1) bare_nodes,countif(lattice_scope='pending') old_pending,
           countif(best_plan=0) displaced,countif(contained=0) displaced_contained
           from al group by all order by 1,2,3,4""")
    # Peer membership, reach and statement preservation are distinct fields.
    csv("statement-anchors","""with src as (
        select 'release' as pool,id,side as location,main_id as kernel from anchors union all
        select 'checks',junction,case when forward and backward then 'both'
        when forward then 'forward' else 'backward' end,kernel from cw union all
        select 'wider',id,reach,main_id from wider)
        select s.*,d.cluster,d.nlevels,a.rep,a.safe_rep,a.optimal,a.choices,r.original,r.first_rep,b.best_plan,b.contained
        from src s left join d on s.kernel=d.id left join al a on s.kernel=a.id
        left join reach r on s.kernel=r.id left join best b on s.kernel=b.id
        order by pool,s.id,location,kernel""")
    assert one("""select count(*),count(distinct a.id),countif(best_plan=0)
                   from anchors a join best on a.main_id=best.id""")== (224,100,0)
    assert one("select count(*),count(distinct junction),countif(best_plan=0) from cw join best on kernel=id")== (109,34,0)
    assert one("""select count(*),count(distinct wider.id),count(main_id),countif(best_plan=0),
        countif(wider.id='C13' and best_plan=0) from wider left join best on main_id=best.id""")== (200,197,14,1,1)
    assert one("""select count(*) from (select r.id from reach r join best b using(id)
        where best_plan& ~original>0)""")== (3,)
    csv("mask-growth","""select id,k.name,k.file,k.start_line,k.end_line,original,first_rep,best_plan,contained
         from reach join best using(id) join k using(id) where best_plan& ~original>0 order by id""")
    assert one("""select count(*) from reach r join best using(id) where contained& ~original>0""")== (0,)
    db.execute("""create table routes as select r.*,b.best_plan,b.contained,k.origin,k.kind,x.declaration_id
          from reach r join best b using(id) join k using(id) left join x on x.main_id=k.id""")
    csv("proof-reach"," union all ".join(f"""select '{a}' AS model,{j} AS export,countif(original&{j}<>0) initial,
         countif({a}&{j}<>0) after_count,countif(original&{j}<>0 and {a}&{j}=0) lost,
         countif(original&{j}=0 and {a}&{j}<>0) gained,
         countif(original&{j}<>0 and {a}&{j}=0 and origin='project') project_lost,
         countif(original&{j}<>0 and {a}&{j}=0 and declaration_id is not null) named_lost
         from routes""" for a in ("first_rep","best_plan","contained") for j in (1,2,4,8,16,31))+" order by 1,2")
    assert one("""select count(*),countif(best_plan=0),countif(declaration_id is not null and best_plan=0)
            from routes where original>0""")== (1484729,34910,17540)
    # Preserve all archive tags. Only record definite dispositions at this scope.
    # A minimum model cannot retain the old consumer body if it never qualifies.
    # Its alias cannot point to a nonoptimal or out-of-class supplier.
    db.execute("""create temp table candidates as select z.producer,z.consumer,z.p,z.c,z.direct,prior.phase,z.exclusive,
          a.rep,a.cluster,a.admitted,a.optimal,a.choices,a.value_dag,b.cluster p_cluster,b.optimal p_optimal,
          (z.direct=2 and not a.optimal and (b.cluster is distinct from a.cluster or not b.optimal)) forced_out,
          (z.direct=2 and a.rep<>z.c and a.rep<>z.p) plan_out from z join al a on z.c=a.id left join al b on z.p=b.id
          left join prior on z.producer=prior.producer and z.consumer=prior.consumer""")
    assert one("""select count(*),countif(forced_out),countif(plan_out),countif(forced_out and phase is null),
             countif(phase is null and (forced_out or p_cluster=cluster)),countif(forced_out and not plan_out)
             from candidates""")== (213730,10195,14325,1723,1732,0)
    assert one("""select countif(phase is null and exclusive),countif(exclusive and (forced_out or p_cluster=cluster)
                   and phase='only entrance') from candidates""")== (0,1929)
    db.execute("""create table pcs as select * from prior union all select producer,consumer,
           case when forced_out then 'no minimum retains this reference' else 'same statement' end
           from candidates where phase is null and (forced_out or p_cluster=cluster)""")
    assert one("select count(*),count(distinct (producer,consumer)) from pcs")== (618051,618051)
    db.execute("""create table revised as select q.*,case when q.lattice_scope<>'pending' then q.lattice_scope
         when a.optimal and a.choices=1 then 'every minimum keeps this proof'
         when not a.optimal then 'no minimum keeps this proof' else 'pending' end statement_scope
         from q left join al a on a.declaration_id=q.declaration_id""")
    assert one("""select count(*),countif(statement_scope='pending'),countif(statement_scope='every minimum keeps this proof'),
           countif(statement_scope='no minimum keeps this proof') from revised""")== (761638,331881,12757,13676)
    parquet("queue","from revised order by declaration_id")
    parquet("credits","from pcs order by producer,consumer")
    parquet("proof-pairs","from candidates order by producer,consumer")
    parquet("assignments","from al order by id")
    csv("new-proof-pairs","""select producer,consumer,p,c,direct,cluster,rep,forced_out from candidates
            where phase is null and (forced_out or p_cluster=cluster) order by producer""")
    summary=dict(all_statements=167248,groups=69708,unmatched_owner=38,nonzero_level_count=4642,
            eligible=162606,eligible_classes=67726,kept_min=1808906,kept_contained=1808913,span_input=2389568,
            earlier_declarations_pending=358314,newly_forced=12757,newly_excluded=13676,still_pending=331881,
            total_declarations=803528,previous_pair_gap=7581326,new_pairs=1732,still_pending_pairs=8197645-618051,
            total_pairs=8197645,mask_changes=rows("""select kind,origin,count(*) n from routes where original>0
              and best_plan=0 group by all order by 1,2"""))
    (out/"statement-review.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(summary)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
