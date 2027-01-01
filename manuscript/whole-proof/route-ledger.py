"""Compile the junction register and independently check the local switch certificates."""
from pathlib import Path
import csv
import json
import sys
import duckdb

HERE=Path(__file__).resolve().parent
REC=HERE/"receipts"


def table(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def run(out):
    if not __debug__:
        raise ValueError("Enable assertions")
    tests=table(REC/"source-junctions.csv")
    sites={r["id"]:r for r in table(out/"family-summary.csv") if r["pool"]=="checks"}
    assert len(sites)==len(tests)==34 and sum(int(r["whole_15_16"])>0 for r in tests)==2
    added=[]
    for article in ("period","earlier","cases","classes"):
        for i,row in enumerate(table(HERE/(article+"-seventeen-uses.csv")),2):
            assert row["assessment"]=="C"
            added.append((row["id"].split(),f"{article}-seventeen-uses.csv#L{i}"))
    assert len(added)==9
    with (out/"route-junctions.csv").open("w",newline="") as f:
        keys=list(tests[0])+["new_parts","new_rows","locations","theorem_locations","input_pairs","pairs_in_covers"]
        w=csv.DictWriter(f,fieldnames=keys,lineterminator="\n")
        w.writeheader()
        for t in tests:
            tag=t["id"]
            s=sites[tag]
            rows=[link for ids,link in added if tag in ids]
            w.writerow(dict(t,new_parts=len(rows),new_rows=" ".join(rows),locations=s["sites"],
                 theorem_locations=s["theorem_sites"],input_pairs=s["pairs"],pairs_in_covers=s["covered_pairs"]))
    assert {t["id"] for t in tests if t["local"]=="open"}=={"J09","J12","J14","J16","J18","J20"}
    blocks=table(out/"route-switches.csv")
    with (HERE.parent/"v2/checks/endpoint-edges.tsv").open(newline="") as f:
        endpoint={int(r[k]) for r in csv.DictReader(f,delimiter="\t") for k in ("producer","consumer")}
    assert len(endpoint)==27
    positions=set()
    for row in blocks:
        v,c1,p1,c2,p2=map(int,row.values())
        assert not (endpoint&{v,c1,c2,p1,p2})
        assert c1!=c2 and p1!=p2
        for c in (c1,c2):
            for p in (p1,p2):
                assert len({p,c,v})==3 and (c,p) not in positions
                positions.add((c,p))
    assert len(positions)==7404
    db=duckdb.connect()
    db.sql("set threads=3;set memory_limit='3GB'")
    for src in ["route-detail","route-switches","route-typed","route-sources"]:
        db.read_csv(str(out/(src+".csv")),header=True).create_view(src.replace("-","_"))
    assert db.sql("""select count(*) from route_switches s join route_typed h
           on (h.producer=s.p1 or h.producer=s.p2) and (h.consumer=s.c1 or h.consumer=s.c2)""").fetchone()==(0,)
    assert db.sql("""select countif(phase is null and bm>0),countif(phase is not null),
         countif(bm is null),sum(occurrences) from route_detail""").fetchone()==(70,635,2,18937)
    assert db.sql("select sum(occurrences),count(*) from route_sources").fetchone()==(18937,16)
    data=json.loads((out/"synthetic-checks.json").read_text())
    assert data["wrong_explicit"]==25 and data["switches"]["independent"]==1851
    print("34 junctions, nine new placements and 7404 disjoint pair positions checked.")


if __name__=="__main__":
    run(Path(sys.argv[1]))
