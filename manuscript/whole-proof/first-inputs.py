"""First named theorem reached along body references. Retain bypasses and first hops."""
from pathlib import Path
import sys
import duckdb

HERE = Path(__file__).resolve().parent


def run(inv, cov, out):
    if not __debug__:
        raise ValueError("Enable assertions")
    out.mkdir(exist_ok=True)
    db = duckdb.connect()
    db.sql("set threads=4;set memory_limit='4GB'")
    for k, v in dict(k=inv/"constants", e=cov/"raw-pairs", covers=cov/"proof_paths").items():
        db.read_parquet(str(v.with_suffix(".parquet"))).create_view(k)
    db.read_csv(str(HERE/"receipts/cover-sites.csv"), header=True).create_view("sites")
    def one(q):
        return db.sql(q).fetchone()
    def dump(name, q):
        db.sql(q).write_csv(str(out/(name+".csv")), header=True)
    def store(name, q):
        db.sql(q).write_parquet(str(out/(name+".parquet")), compression="zstd")
    db.sql("""create table v as select id,block as b,aux_rule='self' as shown,thm_mask as mask
        from k where kind='theorem' and origin='project'""")
    assert one("select count(*),count(distinct b),countif(shown) from v") == (1075031,1075031,651774)
    db.sql("""create table g as select c,p,s.shown as vis,t.shown as stop from e
           join v s on s.id=c join v t on t.id=p where flags&2>0 and u<v""")
    assert one("select count(*),count(distinct (c,p)),countif(vis and stop) from g") == (3022595,3022595,1426636)
    # For each first hop retain all terminal hits, deduplicating at each fixed length.
    db.sql("""create table hits as with recursive walk(c,first_id,p,stop,d) as (
          select c,p,p,stop,1 from g where vis
          union
          select a.c,a.first_id,b.p,b.stop,a.d+1 from walk a join g b on b.c=a.p where not a.stop)
        select c,p,first_id,min(d)::int as lo,max(d)::int as hi from walk where stop group by all""")
    print("hits",one("select count(*),min(lo),max(hi) from hits"),flush=True)
    # Independently start at a named input and walk backwards through helpers.
    db.sql("""create table back as with recursive rev(p,c,vis,hop) as (
           select p,c,vis,p from g where stop
           union
           select r.p,g.c,g.vis,r.c from rev r join g on g.p=r.c where not r.vis)
        select c,p,hop as first_id from rev where vis""")
    assert one("""select count(*) from hits full join back using(c,p,first_id)
        where hits.p is null or back.p is null""") == (0,)
    db.sql("drop table back")
    db.sql("""create table terms as select t.*,m.mask,cp.u is not null as maximal
        from (select c,p,count(*)::int as choices,min(first_id) as first_id,min(lo)::int as lo,
                    max(hi)::int as hi from hits group by all) t
        join v m on m.id=t.c join v n on n.id=t.p
        left join covers cp on cp.v=m.b and cp.u=n.b and cp.named""")
    assert one("""select count(*) from terms where maximal""") == (1158587,)
    assert one("""select count(*) from terms t join v a on a.id=c join v b on b.id=p
         join covers cp on cp.v=a.b and cp.u=b.b where maximal and cp.d<>lo""") == (0,)
    store("first-hops","from hits order by c,p,first_id")
    store("first-inputs","from terms order by c,p")
    db.sql("""create table counts as select v.id as c,v.mask,count(p)::int n,
        coalesce(countif(maximal),0)::int kept,coalesce(countif(lo=1),0)::int direct,coalesce(countif(choices>1),0)::int multiple,
        coalesce(countif(hi>1),0)::int by_helper,coalesce(countif(lo>1),0)::int hidden
        from v left join terms on c=id where shown group by all""")
    db.sql("""create table bundles as select c,first_id,count(*)::bigint n,countif(maximal)::bigint kept
            from terms where choices=1 and lo>1 group by all having n>1""")
    db.sql("""create table report as select *,
        n*(n-1)//2 as forks,kept*(kept-1)//2 as covered,direct*(direct-1)//2 as immediate,
        coalesce(forced,0) as shared,coalesce(in_cover,0) as shared_cover
        from counts left join (select c,sum(n*(n-1)//2)::bigint as forced,
             sum(kept*(kept-1)//2)::bigint as in_cover from bundles group by c) f using(c)""")
    store("input-families","select * exclude(forced,in_cover) from report order by c")
    db.sql("""create table populations as select 'all' as cohort,* from report union all
          select 'common',* from report where mask=31 union all
          select 'export-'||i,r.* from report r,range(5) t(i) where r.mask & (1<<i)>0""")
    dump("family-totals","""select cohort,count(*) consumers,sum(n) inputs,sum(kept) cover_inputs,
        sum(direct) direct,sum(hidden) hidden,sum(multiple) alternate_hops,
        countif(n>=2) joint,countif(kept>=2) joint_cover,countif(direct>=2) joint_direct,
        sum(forks) forks,sum(covered) in_covers,sum(immediate) direct_pairs,
        sum(shared) shared_first,sum(shared_cover) shared_cover,max(n) largest
        from populations group by cohort order by cohort""")
    dump("family-sites","""select distinct pool,s.id,location,kernel,k.name,k.file,k.start_line,k.end_line,
        r.n,r.kept,r.direct,r.hidden,r.multiple,r.forks,r.covered,r.immediate,r.shared,r.shared_cover
        from sites s left join report r on r.c=s.kernel join k on k.id=s.kernel order by 1,2,3,4""")
    db.sql("""create table priority as select distinct kernel as c from sites
          where id in ('G31','G08','G13','G14','G17','J09','J12','J14','J16','J18','J20')""")
    dump("family-priority","""select t.*,k.name,k.file,k.start_line,k.end_line
        from terms t join priority using(c) join k on k.id=p order by c,p""")
    # Enumerate the pairs here to cross-check the degree formulas on the priority set.
    db.sql("""create table pairs as select a.c,a.p as left_id,b.p as right_id,
        a.maximal and b.maximal as both_maximal,a.lo=1 and b.lo=1 as both_direct,
        bool_and(u.first_id=w.first_id) as forced_same,bool_or(u.first_id=w.first_id) as can_share
        from terms a join priority z on z.c=a.c join terms b on a.c=b.c and a.p<b.p
        join hits u on u.c=a.c and u.p=a.p join hits w on w.c=b.c and w.p=b.p group by all""")
    assert one("""select count(*) from report r join priority using(c) left join
        (select c,count(*) n_pair,countif(both_maximal) ma,countif(both_direct) di,
            countif(forced_same) sh,countif(forced_same and both_maximal) sc from pairs group by c) a using(c)
        where (forks,covered,immediate,shared,shared_cover) <>
         (coalesce(n_pair,0),coalesce(ma,0),coalesce(di,0),coalesce(sh,0),coalesce(sc,0))""") == (0,)
    dump("family-pairs","from pairs order by c,left_id,right_id")
    assert one("""select count(*),countif(forced_same),countif(can_share),countif(both_maximal),
        countif(both_direct),countif(not both_direct and not both_maximal) from pairs""")== (1680,0,3,1169,1602,67)
    assert one("""select count(*),sum(n),sum(forks),sum(covered),sum(immediate),sum(shared)
        from report""")== (651774,1438979,4880686,2535647,4821145,1490)
    assert one("select count(distinct id) from sites where pool='checks'")== (34,)
    assert one("select count(*),count(n),sum(n),sum(hidden) from priority left join report using(c)")== (36,32,259,9)
    dump("family-summary","""with unique_sites as (select distinct pool,id,kernel from sites)
         select pool,s.id,count(*) as sites,count(n) as theorem_sites,sum(n) as inputs,sum(kept) as covered_inputs,
             sum(hidden) as hidden_inputs,sum(forks) as pairs,sum(covered) as covered_pairs,
             sum(immediate) as direct_pairs,sum(shared) as shared_pairs
         from unique_sites s left join report on c=kernel group by pool,s.id order by 1,2""")
    print("All named theorem inputs and priority counts checked.")


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
