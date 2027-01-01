"""Check graph and pair alignment, produce population counts and witness paths."""
from collections import defaultdict,deque
from hashlib import sha256
import csv
from pathlib import Path
import sys
from paths import check,connection

R=Path(__file__).resolve().parent/"receipts"


def run(work,index,out):
    db=connection(work)
    with (R/"address-digest.csv").open() as f:
        [record]=csv.DictReader(f)
    check(index/"pairs.csv",record["sha256"])
    digests=[]
    for name in ("arcs","distances"):
        filename=out/(name+".csv")
        digests.append([filename.name,filename.stat().st_size,sha256(filename.read_bytes()).hexdigest()])
    def write(name,fields,rows):
        with (out/("nesting-"+name+".csv")).open("w",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(fields.split())
            w.writerows(rows)
    write("digest","file bytes sha256",digests)
    for key,path in [("idx",index/"pairs.csv"),("arcs",out/"arcs.csv"),("dist",out/"distances.csv"),
                     ("chosen",R/"address-pairs.csv"),("judged",out/"nesting-pairs.csv")]:
        db.read_csv(str(path),header=True).create_view(key)
    def query(sql):
        return db.sql(sql).fetchall()
    def export(name,sql):
        db.sql(sql).write_csv(str(out/("nesting-"+name+".csv")),header=True)
    assert query("select count(*),countif(c<=p),countif(depth=1) from arcs")==[(1438979,0,1426636)]
    assert query("select count(*),count(distinct ordinal),countif(left_to_right!=0 or right_to_left<0) from dist")==[(4880686,4880686,0)]
    db.sql("""create table all_pairs as
        select i.*,right_to_left as hops,case when s.ordinal is null then 'outside'
            when s.focus then 'earlier' else 'new' end as subset,
            case when right_to_left=0 then 'unrelated_in_graph'
              when right_to_left=1 then 'adjacent' else 'longer' end as relation
        from idx i join dist d using(ordinal) left join chosen s using(ordinal)""")
    assert query("""select count(*),countif((hops=1)!=(arcs.p is not null))
        from all_pairs left join arcs on all_pairs.right_id=arcs.c and all_pairs.left_id=arcs.p""")==[(4880686,0)]
    assert query("""select count(*) from all_pairs i join arcs a on i.c=a.c and i.left_id=a.p
        join arcs b on i.c=b.c and i.right_id=b.p
        where a.depth=i.left_depth and b.depth=i.right_depth""")==[(4880686,)]
    counts=query("""select subset,count(*),countif(hops=0),countif(hops=1),countif(hops>1),max(hops)
                    from all_pairs group by subset order by subset""")
    print(counts)
    assert counts==[("earlier",1680,1561,45,74,16),("new",3300,2987,165,148,19),
                    ("outside",4875706,4374143,294687,206876,35)]
    write("summary","scope pairs no_path one_hop multiple_hops maximum",counts)
    export("distribution","""select subset,full_mask,body_mask,hops,count(*) as pairs,count(distinct c) as sites
        from all_pairs group by all order by all""")
    export("overlap","""with counts as (select left_id,right_id,hops,count(*) as uses,
        countif(subset!='outside') as chosen_uses from all_pairs group by all)
        select chosen_uses>0 as seen,uses,hops,count(*) as combinations
        from counts group by all order by all""")
    export("agreement","""select case when prior='separate' then 'different' else prior end as earlier,
        second,proposed,relation,count(*) as pairs from all_pairs join judged using(ordinal,c,left_id,right_id)
        where subset='new' group by all order by all""")
    export("roots","""select i+1 as root,scope,relation,count(*) as pairs,count(distinct c) as sites
        from all_pairs cross join range(5) as r(i)
        cross join (values ('full'),('body')) as masks(scope)
        where ((case when scope='full' then full_mask else body_mask end) & (1<<i))!=0
        group by all order by all""")
    assert query("select count(*) from (select distinct left_id,right_id from all_pairs)")==[(3691532,)]
    print(query("""select count(*),countif(peak=0),countif(peak=1),countif(peak>=2) from
                   (select c,max(hops) peak from all_pairs group by c)"""))
    print(query("""select proposed,count(*),countif(hops=1),countif(hops>1) from
             all_pairs join judged using(ordinal,c,left_id,right_id) group by all"""))
    # Independently recover a shortest witnessing route for each selected positive result
    # and for the extra consumer with the deepest omitted example. One row per contracted edge.
    positive=query("""select ordinal,c,left_id,right_id,hops,subset from all_pairs
                   where hops>0 and (subset!='outside' or c=1247196) order by ordinal""")
    assert sum(scope!="outside" for *_,scope in positive)==432
    assert sum(d==35 for *_,d,_ in positive)==1
    export("frequent","""select left_id,right_id,count(*) as occurrences,
             countif(subset!='outside') as in_original,max(hops) as hops
             from all_pairs group by left_id,right_id order by occurrences desc,left_id,right_id limit 10""")
    adj=defaultdict(list)
    with (out/"arcs.csv").open() as f:
        stream=csv.reader(f)
        next(stream)
        for u,v,d in stream:
            adj[int(u)].append((int(v),int(d)))
    def route(src,dst):
        previous={src:None}
        queue=deque([src])
        while queue:
            x=queue.popleft()
            if x==dst:
                break
            for y,d in adj[x]:
                if y>=dst and y not in previous:
                    previous[y]=(x,d)
                    queue.append(y)
        steps=[]
        while dst!=src:
            x,d=previous[dst]
            steps.append((x,dst,d))
            dst=x
        return steps[::-1]
    paths=[]
    nodes=set()
    for ordinal,c,i,j,d,scope in positive:
        chain=route(j,i)
        assert len(chain)==d
        for k,(u,v,n) in enumerate(chain,1):
            paths.append((ordinal,c,i,j,scope,k,d,u,v,n))
            nodes.update((u,v,c))
    write("paths","ordinal consumer destination source subset step hops src_id dst_id depth",paths)
    db.execute("create temp table address as select * from k where id in (select unnest(?))",[sorted(nodes)])
    assert query("select count(*),countif(kind!='theorem' or aux_rule!='self') from address")==[(len(nodes),0)]
    export("nodes","select id,name,file,start_line,end_line,thm_mask from address order by id")
    print(len(paths),"steps at",len(nodes),"locations")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run(*map(Path,sys.argv[1:]))
