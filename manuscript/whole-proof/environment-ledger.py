"""Store actual compiled witnesses separately from the two synthetic stress tests."""
import sys,duckdb
from pathlib import Path
HERE=Path(__file__).resolve().parent

def run(base,cov,out):
    if not __debug__:raise ValueError("Enable assertions")
    db=duckdb.connect()
    db.sql("set threads=4;set memory_limit='5GB'")
    for v,p in [("k",base/"constants"),("x",base/"declarations"),("n",out/"env-nodes"),
               ("j",out/"env-join"),("l",out/"env-links"),("rp",cov/"raw-pairs"),
               ("m",out/"reconcile"),("q",cov/"queue"),("pr",cov/"credits"),
               ("t",out/"env-tests"),("z",out/"env-examples")]:
        db.read_parquet(str(p)+".parquet").create_view(v)
    def one(s):return db.sql(s).fetchone()
    def dump(name,s):db.sql(s).write_parquet(str(out/(name+".parquet")),compression='zstd')
    def csv(name,s):db.sql(s).write_csv(str(out/(name+".csv")),header=True)
    # Reproduce the observed references independently of the prefix experiment.
    db.sql("""create temp table keys15 as select k.id,k.shared_aux,aux_rule='self' main,x.declaration_id d
             from k join x using(decl) where x.declaration_id is not null""")
    db.sql("""create temp table raw as select producer,consumer,r.p,r.c,r.flags,
        a.shared_aux pshared,b.shared_aux cshared,a.main pmain,b.main cmain
        from rp r join keys15 a on r.p=a.id join keys15 b on r.c=b.id
        join m on a.d=producer and b.d=consumer where m.newpair or m.pending""")
    assert one("""select count(*),count(distinct producer) from raw join m using(producer,consumer)
              where assessment='helper' and (pshared or cshared)""")[1]==3116
    assert one("""select count(*) from m join j u on producer=u.old_id join j v on consumer=v.old_id
        join l on l.p=u.id and l.c=v.id join n s on u.id=s.id join n t on v.id=t.id
        join x a on a.declaration_id=producer join x b on b.declaration_id=consumer
        where (m.newpair or m.pending) and assessment='environment' and s.file=a.file and t.file=b.file
        and s.name=a.decl and t.name=b.decl and l.flags=m.plain""")== (1305,)
    assert one("""select p.name,c.name,r.flags,p.decl,p.start_line,c.start_line from rp r
        join k p on r.p=p.id join k c on r.c=c.id where r.p=1406124 and r.c=1406125""")== (
        "LateralTheory.E.StepKPf.ChasePf.rL_ι_assoc","LateralTheory.E.ChaseBPf.rL_rD",2,
        "LateralTheory.E.StepKPf.ChasePf.rD_ι_assoc",9,59)
    assert one("""select a.declaration_id,b.declaration_id from rp r join k p on r.p=p.id join k c on r.c=c.id
         join x a on a.name=p.name and 'src/'||a.file=p.file and a.line=p.start_line
         join x b on b.main_id=c.id where r.p=1406124 and r.c=1406125""")== (634381,634393)
    assert one("select count(*),countif(flags=2) from rp where p=1470391 and c in (1470393,1470545)")== (2,2)
    assert one("select flags from rp where p=1336198 and c=1336213")== (2,)
    db.sql("""create table award as select *,case
        when assessment='environment' then 'ambient declaration reference'
        when assessment='helper' then 'shared auxiliary attribution'
        when producer=634381 and consumer=634393 then 'nested command reference' end as disposition
        from m where m.newpair or m.pending""")
    assert one("""select count(*),countif(pending),countif(newpair),countif(pending and disposition is not null),
             countif(newpair and disposition is not null) from award""")[1:]==(4527,4783,4182,4422)
    # Four remaining explicitly tagged examples outside the successor register.
    db.read_csv(str(HERE.parents[1]/"backwards-audit/explicit-pairs.csv"),header=True).create_view("xp")
    db.sql("""create table remaining as select e.producer,e.consumer,e.operation_ids,e.kind_mask,
             r.p,r.c,r.flags,kp.name as input_name,kc.name as consumer_name,kp.aux_rule
        from (from xp anti join pr using(producer,consumer) anti join m using(producer,consumer)) e
        join keys15 b on b.d=e.consumer and b.main join rp r on b.id=r.c
        join keys15 a on a.id=r.p and a.d=e.producer and not a.shared_aux
        join k kp on r.p=kp.id join k kc on r.c=kc.id
        where r.p in (1052957,1052949,89148,90165)""")
    assert one("select count(*),count(distinct (producer,consumer)),countif(flags=kind_mask) from remaining")== (4,4,4)
    csv("env-explicit","from remaining order by producer")
    dump("witnesses","from raw order by producer,consumer,p,c")
    dump("credits","""select * from pr union all select producer,consumer,disposition from award
            where newpair and disposition is not null
            union all select producer,consumer,'explicit example checked' from remaining order by producer,consumer""")
    dump("queue","""select q.*,coalesce(a.disposition,q.cover_scope) as env_scope from q
        left join award a on a.producer=q.declaration_id and a.pending order by declaration_id""")
    db.read_parquet(str(out/"credits.parquet")).create_view("credits")
    db.read_parquet(str(out/"queue.parquet")).create_view("queue")
    assert one("select count(*),count(distinct(producer,consumer)) from credits")== (807309,807309)
    assert one("select count(*) from queue where env_scope='pending'")== (345,)
    assert one("select count(*) from credits c anti join (select producer,consumer from xp union select producer,consumer from m) a using(producer,consumer)")== (0,)
    assert one("select count(*) from xp anti join credits using(producer,consumer)")== (0,)
    assert one("select count(*) from m anti join credits using(producer,consumer)")== (361,)
    csv("env-pending","""select producer,consumer,pending,newpair,assessment,f,role14
            from award where disposition is null order by producer""")
    csv("env-raw","""select r.*,a.pending from raw r join award a using(producer,consumer)
          where a.assessment='helper' qualify row_number() over(partition by producer order by cmain desc,pshared desc,p,c)=1
          order by producer""")
    csv("env-ambient","""select z.producer,z.consumer,z.p,z.c,z.flags,a.pending from z
          join award a using(producer,consumer) where z.cat=1 and a.assessment='environment' order by producer""")
    csv("env-locations-by-role","""select m.producer,m.consumer,assessment,case when m.producer=634381 then 'nested'
         else 'withheld' end as decision, f,role14 from m where assessment='location' order by producer""")
    print("Structural roles verified")
    print(db.sql("""select assessment,disposition,count(*) n,countif(pending) pending,countif(newpair) newpair
             from award group by all order by 1,2""").fetchall())

if __name__=="__main__":run(*map(Path,sys.argv[1:]))
