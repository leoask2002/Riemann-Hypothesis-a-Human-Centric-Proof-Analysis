"""Test candidate pairs against the archived distance, tie, mask and cut invariants."""
from pathlib import Path
import duckdb,json,sys,numpy as np,pandas as pd
HERE=Path(__file__).resolve().parent

def fifo(rows):
    order=np.full(1063440,-1,'i4')
    old,dist,nextid=[rows[n] for n in ['declaration_id','min_distance','nearest_next_consumer']]
    base=0
    for depth in range(1+max(dist)):
        ids=old[dist==depth]
        if depth:
            parents=nextid[dist==depth]
            assert (order[parents]>=0).all()
            ids=ids[np.lexsort((ids,order[parents]))]
        else:assert list(ids)==list(range(1022210,1022215))
        order[ids]=np.arange(base,base+len(ids))
        base+=len(ids)
    return pd.DataFrame(dict(vertex=old,ord=order[old]))

def run(base,cov,out):
    if not __debug__:raise ValueError("Enable assertions")
    db=duckdb.connect()
    db.sql("set threads=4;set memory_limit='6GB'")
    for v,p in [("x",base/"declarations"),("n",out/"env-nodes"),("j",out/"env-join"),
                ("l",out/"env-links"),("a",cov/"checked"),("q",cov/"queue"),("prior",cov/"credits")]:
        db.read_parquet(str(p)+".parquet").create_view(v)
    db.read_csv(str(HERE.parents[1]/"backwards-audit/explicit-pairs.csv"),header=True).create_view("exp")
    db.read_csv(str(HERE.parents[1]/"reconstruction-v2/rh-methods.csv"),header=True).create_view("cards")
    db.sql("create table cut as select distinct prerequisite_id producer,consumer_id consumer,true as banned from cards")
    df=fifo(db.sql("select declaration_id,min_distance,nearest_next_consumer from x where declaration_id is not null order by 1").fetchnumpy())
    db.register("fifo",df)
    def one(s):return db.sql(s).fetchone()
    def dump(name,s):db.sql(s).write_parquet(str(out/(name+".parquet")),compression="zstd")
    def csv(name,s):db.sql(s).write_csv(str(out/(name+".csv")),header=True)
    db.sql("""create table attrs as select x.declaration_id::int as d,x.export_mask::int mask,x.min_distance::int h,
        x.via_body_only::int body,x.survives_56_pair_cut::int cut,x.nearest_next_consumer::int nextid,
        f.ord,g.ord first_visit,comparison<>'no_same_file_name' as strict
        from x join fifo f on f.vertex=declaration_id left join fifo g on g.vertex=nearest_next_consumer""")
    db.sql("""create table proj as select n.id,n.parent,n.guess,t.old_id::int as d,n.kernel_mask
              from j n join j t on n.parent=t.id where t.old_id is not null""")
    db.sql("""create table raw as select u.d as producer,v.d as consumer,l.p,l.c,l.flags,case
            when l.p=u.parent and l.c=v.parent then 1
            when u.guess or v.guess then 4
            when u.kernel_mask is not null and v.kernel_mask is not null then 2
            else 3 end as cat
            from l join proj u on u.id=l.p join proj v on v.id=l.c where u.d<>v.d""")
    db.sql("""create table fx as select producer,consumer,bit_or(flags) f,
            bit_or(flags) filter(cat=1) plain,bit_or(flags) filter(cat<=3) known,
            min(cat)::utinyint best from raw group by all""")
    db.sql("""create table tests as select l.*,s.strict and t.strict as exact_files,
         t.mask & s.mask<>t.mask bad_mask, s.h>t.h+1 bad_distance,
         s.h=t.h+1 and t.ord<s.first_visit bad_tie,
         (t.cut>s.cut and banned is null) bad_cut,
         t.body>s.body and f&2<>0 bad_body,kind_mask as explicit,kind_mask<>f bad_explicit,
         s.nextid=l.consumer as successor from fx l join attrs s on s.d=producer join attrs t on t.d=consumer
         left join cut using(producer,consumer) left join exp using(producer,consumer)""")
    db.sql("""create view errors as select *,bad_mask or bad_distance or bad_tie or bad_cut as invalid
            from tests where bad_mask or bad_distance or bad_tie or bad_cut or bad_body or bad_explicit""")
    db.sql("""create table comparison as select producer,consumer,role14,evidence,
        s.strict and t.strict as same_files, q.cover_scope='pending' as pending,
        prior.phase is null as newpair, f,plain,known,best,
        case when not s.strict or not t.strict then 'location'
             when f is null then 'absent'
             when best=1 then 'environment'
             when best=2 then 'helper'
             when best=3 then 'mixed'
             else 'inferred' end as assessment
        from a left join fx using(producer,consumer) join attrs s on s.d=producer join attrs t on t.d=consumer
        left join q on producer=q.declaration_id left join prior using(producer,consumer)""")
    assert one("select count(*) from comparison")== (806998,)
    for sql in ["select f,count(*) from tests group by all order by 1",
        "select count(*),countif(exact_files),count(known),count(plain),countif(successor),count(explicit) from tests",
        "select count(*),countif(invalid),countif(bad_mask),countif(bad_distance),countif(bad_tie),countif(bad_cut),countif(bad_body),countif(bad_explicit) from errors",
        "select assessment,count(*),countif(pending),countif(newpair),countif(f is null) from comparison group by all order by 1",
        "select count(*) from exp anti join tests using(producer,consumer)"]:
        print(db.sql(sql).fetchall(),flush=True)
    csv("environment-rejections","from errors order by producer,consumer")
    csv("environment-missing","from comparison where f is null order by producer,consumer")
    csv("environment-cases","""select assessment,evidence,role14,count(*) n,countif(pending) declarations,
        countif(newpair) as pairs from comparison group by all order by 1,2,3""")
    dump("reconcile","from comparison order by producer")
    dump("env-tests","from tests order by producer,consumer")
    dump("env-examples","""select r.*,c.assessment from raw r join comparison c using(producer,consumer)
            where c.newpair or c.pending order by producer,consumer,cat,p,c""")

if __name__=="__main__":run(*map(Path,sys.argv[1:]))
