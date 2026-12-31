"""Cross-check application outputs, derive compact nested queue and reconcile counts."""
from collections import Counter
import csv
import json
from pathlib import Path
import sys

import duckdb

from second import read


def main(out):
    def load(name):
        return json.loads((out/(name+".json")).read_text())

    def verify_links(node,ids):
        if isinstance(node,int):
            return ids[node],[]
        head,links=verify_links(node[0],ids)
        slot=sum(p==head for p,_,_ in links)
        for pos,child in enumerate(node[1:],slot+1):
            arg,sub=verify_links(child,ids)
            links=links+[(head,pos,arg)]+sub
        return head,links

    applications=read(out/"applications.csv")
    args=read(out/"arguments.csv")
    from collections import defaultdict
    groups=defaultdict(list)
    for r in args:
        groups[r["consumer"]].append(r)
    assert len(applications)==len(groups)==3390 and len(args)==12767
    assert [(r["consumer"],r["name"]) for r in args if not r["producer"]]==[("531941","trivial")]
    nested=[]
    for r in applications:
        rows=groups[r["consumer"]]
        ids=[int(t["kernel"]) for t in rows]
        assert len(set(ids))==len(ids)==int(r["n"])
        assert ids==list(map(int,r["occurrences"].split()))
        head,links=verify_links(json.loads(r["tree"]),ids)
        assert head==int(r["head_kernel"])
        assert sorted(links)==sorted((int(t["applied_to"]),int(t["argument_position"]),int(t["kernel"]))
                                     for t in rows if t["applied_to"])
        nested_body=any(a!=head for a,_,_ in links)
        assert nested_body==(r["form"]=="nested")
        if nested_body:
            nested.append({k:r[k] for k in ("consumer","name","file","start","end","nearest_next_consumer",
                                             "min_distance","depth","arity","n","source")})
    assert len(nested)==253
    with (out/"nested.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(nested[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(nested,key=lambda r:(int(r["min_distance"]),int(r["consumer"]))))
    assert len(read(out/"rejected.csv"))+len(applications)==4073
    assert Counter(t['producer'] for t in groups['673388'])==Counter(['673392','673426','673387'])
    assert [v['token'].split(".")[-1] for v in groups['514617']]==['supplyOfAdmOf','hostOfField']
    db=duckdb.connect()
    for v,f in [("p","pair-roles"),("q","updated-queue"),("s","successors")]:
        db.read_parquet(str(out/(f+".parquet"))).create_view(v)
    assert db.sql("select count(*),count(distinct producer) from s").fetchone()==(806998,806998)
    assert dict(db.sql("select evidence,count(*) from s group by 1").fetchall())==load("successors")["evidence"]
    assert dict(db.sql("select membership,count(*) from p group by 1").fetchall())=={
        "already":2242,"successor":56697,"unconfirmed":19759}
    assert db.sql("select count(*) from p where membership='successor' and old_status is not null").fetchone()==(8,)
    assert load("compositions")["remaining_pair_gap"]==8197645-2292-56697==8138656
    counts=dict(db.sql("select updated_disposition,count(*) from q group by 1").fetchall())
    assert counts==load("radius")["queue"] and counts["pending"]==803528-41865-12-13-109-3375-175==757979
    assert load("radius")["states"]=={"possible field use":11,"absent":152,
                                      "passes without projection":30,"stopped by specialization":2}
    assert len(read(out/"literature-calls.csv"))==312
    assert len(read(out/"literature-fields.csv"))==141
    print("All 3390 application trees, 253 nested cases and both queue totals checked.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main(Path(sys.argv[1]))
