"""Check source receipts and reached value edges. Supply the original Lean checkout, the
Shore data directory and the output from the statement review. Requires DuckDB.
This checks identifiers and graphs only. It does not check the mathematics.
"""
from pathlib import Path
from hashlib import sha256
from csv import DictReader
from collections import Counter
import sys

lean,inv,alt=map(Path,sys.argv[1:])
if not __debug__: raise ValueError('Enable assertions')
import duckdb

pairs = {
    "C01": [(476373,476379),(481316,481320),(481316,481321)],
    "C02": [(516091,516092),(516091,516093),(516092,516094),(516093,516094),
            (474233,474235),(496616,498696)],
    "C05": [(1160252,1160253),(1160252,1160263),(1160253,1160263)],
    "C11": [(1148587,1148588),(1148588,1148589),(1148588,1148617),(1186895,1186909)],
    "G28": [(217836,217838),(216868,216872)],
}
db = duckdb.connect()
db.execute("set threads=4")

for v, p in (("c",inv/"constants.parquet"), ("e",inv/"edges.parquet"),
             ("r",alt/"reach.parquet"), ("b",alt/"plan-reach.parquet"),
             ("p",alt/"plan.csv")):
    db.execute(f"create view {v} as select * from '{p}'")
with (Path(__file__).resolve().parent/"receipts/wider-targets.csv").open() as f:
    recorded=[row for row in DictReader(f) if row["id"] in pairs]
assert Counter(row["id"] for row in recorded) == Counter(C01=1,C02=1,C05=1,C11=2,G28=1)
for row in recorded:
    assert row["in_cone"]=="false" and row["reach"]=="outside five" and not row["main_id"]
    path="src/"+row["ref"].split("/src/")[1].split("#")[0]
    data=(lean/path).read_bytes()
    assert sha256(data).hexdigest()==row["sha256"]
    assert db.execute("select count(*) from c where name=? or (file=? and start_line<=? and end_line>=?)",
        [row["decl"],path,int(row["end_line"]),int(row["start_line"])]).fetchone()==(0,)
ids=sorted({i for edges in pairs.values() for edge in edges for i in edge})
rows=db.execute("""select c.id,c.name,thm_mask,original,first_rep,best_plan,contained,rep
    from c join r using(id) join b using(id) left join p using(id)
    where c.id in (select unnest(?))""",[ids]).fetchall()
assert len(rows)==len(ids)
redirect={}
for i,name,*masks,rep in rows:
    assert masks==[31]*5, (i,name,masks)
    if rep not in (None,i):
        redirect[i]=rep
assert redirect=={481316:476373,496616:474233}
# Convention in the graph is consumer -> premise. Print in application order.
found=set(db.execute("""select dst_id,src_id from e where via='value'
    and dst_id in (select unnest(?)) and src_id in (select unnest(?))""",[ids,ids]).fetchall())
for item, edges in pairs.items():
    for a,b in edges:
        assert (a,b) in found
        assert b not in redirect
        print(item, a, "->", b, "all five", "supplier "+str(redirect[a]) if a in redirect else "")
print(len(recorded),"outside sites,",len(ids),"reached constants,",sum(map(len,pairs.values())),"value edges")
