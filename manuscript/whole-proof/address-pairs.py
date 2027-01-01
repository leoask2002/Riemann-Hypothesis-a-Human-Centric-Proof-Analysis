"""Index every unordered pair of first theorem inputs. Usage in address-replay.md."""
from collections import defaultdict
import csv
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import breadth_first_order

from paths import connection, ROOTS

HERE = Path(__file__).resolve().parent
DESCENT = {1324226, 1324228, 1324463, 1344260, 1344262, 1344448, 1344449, 1344450}
EXTRA = {
    "descent": DESCENT,
    "trace": {1361234, 1361378, 1361385, 1361397, 1361407},
    "host": {240327, 240473, 242365, 243283, 243349, 245419, 245420, 245421},
}


def read(name):
    with (HERE / "receipts" / (name + ".csv")).open(newline="") as f:
        yield from csv.DictReader(f)


def write(out, name, header, rows):
    with (out / ("address-" + name + ".csv")).open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)


def roots(db):
    # This graph includes definitions. Restrict only during pair formation.
    meta = db.execute("select id,thm_mask from k order by id").fetchnumpy()
    n = len(meta["id"])
    assert np.array_equal(meta["id"], np.arange(n))
    full = meta["thm_mask"]
    edges = db.execute("select src_id::int x,dst_id::int y from e where via='value'").fetchnumpy()
    g = coo_matrix((np.ones(len(edges["x"]), np.uint8), (edges["x"], edges["y"])), shape=(n,n)).tocsr()
    assert g.nnz == len(edges["x"]) == 109360356
    del edges
    body = np.zeros(n, np.uint8)
    for i,name in enumerate(ROOTS):
        [(root,)] = db.execute("select id from k where name=?", [name]).fetchall()
        body[breadth_first_order(g, root, directed=True, return_predecessors=False)] |= 1 << i
    assert np.all((body & full) == body)
    assert (body != 0).sum() == 1452198 and (body == 31).sum() == 1452166
    db.register("body", {"id": meta["id"], "body_mask": body})
    return body


def address(db, out):
    # Independent replay from the two public files without the intermediate cover graph.
    db.sql("""create table t as select id,aux_rule='self' as named,thm_mask as full_mask,body_mask
              from k join body using(id) where kind='theorem' and origin='project'""")
    db.sql("""create table g as select a.id as c,b.id as p,a.named as first,b.named as last
              from e join t a on src_id=a.id join t b on dst_id=b.id where via='value'""")
    assert db.sql('select count(*),countif(first and last) from g').fetchone() == (3022595,1426636)
    db.sql("""create table inputs as with recursive walk(c,p,last,depth) as (
                select c,p,last,1 from g where first
                union
                select a.c,b.p,b.last,a.depth+1 from walk a join g b on a.p=b.c where not a.last)
              select c,p,min(depth)::int as d from walk where last group by c,p""")
    assert db.sql("select count(*),countif(d>1) from inputs").fetchone() == (1438979,12343)
    assert db.sql("""select count(*) from inputs i join t a on i.c=a.id join t b on i.p=b.id
                     where a.body_mask & b.body_mask != a.body_mask""").fetchone() == (0,)
    db.sql("""create table counts as with x as (select t.id as c,t.full_mask,t.body_mask,count(i.p)::int as n,
              countif(i.d=1)::int as direct from t left join inputs i on t.id=i.c where named group by all),
              y as (select *,n*(n-1)//2 as pairs from x)
              select *,sum(pairs) over(order by c)::bigint as final from y""")
    assert db.sql("select count(*),countif(n>=2),max(final) from counts").fetchone() == (651774,253435,4880686)
    db.sql("""create view catalogue as
        select row_number() over(order by a.c,a.p,b.p) as ordinal,a.c,a.p as left_id,b.p as right_id,
            a.d as left_depth,b.d as right_depth,full_mask,body_mask
        from inputs a join inputs b on a.c=b.c and a.p<b.p join counts q on a.c=q.c""")
    db.sql("select * from catalogue order by ordinal").write_csv(str(out/"pairs.csv"),header=True)
    db.read_csv(str(out/"pairs.csv"),header=True).create_view("indexed")
    # Verify the inverse ordinal independently by counting blocks of equal left endpoint.
    db.sql("""create table ranked as select c,p,row_number() over(partition by c order by p)-1 as j from inputs""")
    assert db.sql("""select count(*),count(distinct ordinal),countif(i.ordinal!=x.final-x.pairs+
              (a.j*(2*x.n-a.j-1))//2 + (b.j-a.j)),countif(left_depth=1 and right_depth=1)
              from indexed i join counts x using(c) join ranked a on a.c=i.c and a.p=i.left_id
              join ranked b on b.c=i.c and b.p=i.right_id""").fetchone() == (4880686,4880686,0,4821145)
    digest = sha256()
    with (out/"pairs.csv").open('rb') as f:
        for chunk in iter(lambda:f.read(2**20), b""):
            digest.update(chunk)
    write(out,"digest","file bytes sha256",[["pairs.csv",(out/"pairs.csv").stat().st_size,digest.hexdigest()]])


def descent(out):
    # First observed stage for each theorem in this hand reading.
    # Stage names are local to a single consumer, never pooled by spelling.
    marks = {
        1324228: [
            ("context", 54, 125, [82851]),
            ("component", 68, 70, [280687]),
            ("parameters", 71, 75, [592815, 612045, 614025]),
            ("length", 76, 90, [599034, 1324226]),
            ("rigidity", 91, 99, [614043]),
            ("split", 117, 121, [808509, 814373]),
            ("infinity", 122, 125, [595799])],
        1324463: [("speh", 24, 24, [1324229, 1324462])],
        1344260: [("unramified",130,134,[1344259]), ("dual",135,137,[612169,1288745]),
                  ("recover",139,139,[1324228])],
        1344262: [("normalize",29,31,[595676])],
        1344448: [("weak",26,26,[1344262,1324510,1324526,1344447]),
                  ("normalize",26,26,[1325070,1325071])],
        1344449: [("apply",28,29,[1344260]), ("select",28,29,[1344448]),
                  ("unitary",28,29,[1324526]),
                  ("recover",28,29,[604639,1018903,1301953,1324463,1324465,1324510,1324522])],
        1344450: [("restrict",31,31,[1344252,1344449])],
    }
    index = {(c,p):(g,lo,hi) for c,steps in marks.items() for g,lo,hi,ps in steps for p in ps}
    with (out/"address-inputs.csv").open(newline="") as f:
        actual = {(int(r["c"]),int(r["p"])) for r in csv.DictReader(f) if int(r["c"]) in DESCENT}
    assert len(index)==36 and index.keys()==actual
    write(out,"roles","c p step lo hi",[[c,p,*v] for (c,p),v in sorted(index.items())])
    pairs = []
    with (out/"address-pairs.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            c=int(row["c"])
            if c not in DESCENT:
                continue
            assert row["focus"]=="false"
            a,b = int(row["left_id"]),int(row["right_id"])
            x,y=index[c,a][0],index[c,b][0]
            relation = ("context" if "context" in (x,y) else
                        "same" if x==y else
                        "separate" if {x,y}=={"split","infinity"} else "different")
            pairs.append([row["ordinal"],c,a,b,x,y,relation])
    assert len(pairs)==123
    write(out,"descent","ordinal c left_id right_id left_role right_role comparison",pairs)


def scopes(db, out):
    sites = defaultdict(set)
    for r in read("family-sites"):
        sites[int(r["kernel"])].add(r["id"])
    assert len(sites) == 183
    keys = set(sites).union(*EXTRA.values())
    db.sql("create temp table selected(c integer, old boolean, focus boolean, descent boolean)")
    prior = {int(r["c"]) for r in read("reading-sites")}
    db.executemany("insert into selected values (?,?,?,?)",[(c,c in sites,c in prior,c in DESCENT) for c in sorted(keys)])
    assert len(prior)==36 and prior.issubset(sites)
    db.sql("create view selected_pairs as select * from indexed join selected using(c)")
    old = {(int(r["c"]),int(r["left_id"]),int(r["right_id"])) for r in read("family-pairs")}
    assert len(old) == 1680
    assert set(db.sql("select c,left_id,right_id from selected_pairs where focus").fetchall()) == old
    status = {r["id"]:r["population"] for r in read("reading-status")}
    tables = [("all",None),("old",set(sites)),("priority",prior),("extended",keys),*EXTRA.items()]
    for population in ("operation","junction","wider"):
        ids={k for k,v in status.items() if v==population}
        assert ids, population
        tables.append((population,{c for c,v in sites.items() if ids & v}))
    totals=[]
    for name,group in tables:
        where = "" if group is None else " where c in ("+",".join(map(str,sorted(group)))+")"
        totals.append([name,*db.sql("""select count(*),sum(n),countif(n>=2),sum(pairs),
                    sum(direct*(direct-1)//2),sum(if(body_mask<>0,pairs,0)),sum(if(body_mask=31,pairs,0))
                    from counts"""+where).fetchone()])
    write(out,"scope","scope theorem_sites inputs joint pairs direct value_any value_five",totals)
    print(totals,flush=True)
    masks = db.sql("""select full_mask,body_mask,count(*),sum(n),sum(pairs) from counts group by all order by 1,2""").fetchall()
    write(out,"masks","full_mask body_mask theorem_sites inputs pairs",masks)
    ranges=[]
    for c,name,file,start,end,n,pairs,final,full,body in db.sql("""select s.c,k.name,k.file,k.start_line,k.end_line,
               q.n,q.pairs,q.final,k.thm_mask,b.body_mask from selected s join k on k.id=s.c
               join body b on b.id=s.c left join counts q on q.c=s.c order by s.c""").fetchall():
        ranges.append([c," ".join(sorted(sites.get(c,[])))," ".join(g for g,v in EXTRA.items() if c in v),
                       name,file,start,end,n,pairs,final-pairs+1 if pairs else None,final if pairs else None,full,body])
    assert len(ranges)==len(keys)
    write(out,"sites","c prior_ids added_scope name file start end inputs pairs first last full_mask body_mask",ranges)
    db.sql("""select i.c,i.p,i.d,k.name,k.file,k.start_line,k.end_line from inputs i join selected using(c)
              join k on k.id=i.p order by 1,2""").write_csv(str(out/"address-inputs.csv"),header=True)
    db.sql("select * from selected_pairs order by ordinal").write_csv(str(out/"address-pairs.csv"),header=True)


if __name__ == "__main__":
    folder,out=map(Path,sys.argv[1:])
    out.mkdir(exist_ok=True, parents=True)
    db=connection(folder)
    roots(db)
    address(db,out)
    scopes(db,out)
    descent(out)
