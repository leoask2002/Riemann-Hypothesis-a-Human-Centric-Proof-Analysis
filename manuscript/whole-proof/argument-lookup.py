"""Enumerate span overlaps and distinguish components from nearby citations."""
import csv
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

HERE=Path(__file__).resolve().parent
PATTERN=re.compile(r'riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/(src/[^#]+)#L(\d+)(?:-L(\d+))?')


def rows(f):
    with f.open(newline="") as stream:
        yield from csv.DictReader(stream)


def path(f):
    return HERE/"receipts"/("argument-"+f+".csv")


def match(out):
    spans=defaultdict(set)
    for r in rows(path("sites")):
        spans[r["file"]].add(("c"+r["c"],int(r["lo"]),int(r["hi"])))
    for r in rows(HERE/"receipts/family-priority.csv"):
        spans[r["file"]].add(("p"+r["p"],int(r["start_line"]),int(r["end_line"])))
    assignments={}
    for line in (HERE/"argument-readings.txt").read_text().splitlines():
        name,index,where,status,reason=line.split(" ",4)
        key=(name,int(index))
        assert key not in assignments and status in {"nearby","trade","part","context"}
        assignments[key]=where,status,reason
    stages={r["c"]+"."+r["stage"]:defaultdict(list) for r in rows(path("steps"))}
    counts=Counter()
    applied=set()
    with (out/"argument-addresses.csv").open("w",newline="") as stream:
        w=csv.writer(stream,lineterminator="\n")
        w.writerow("file record id source_grade target_hits consumer_hits stages reading limit".split())
        # Freeze the roster so later additions do not silently change this test.
        for filename in (HERE/"argument-roster.txt").read_text().splitlines():
            name=filename.removesuffix('.csv').removesuffix('-uses')
            for j,r in enumerate(rows(HERE/filename),1):
                key=(name,j)
                def hits(col):
                    result=set()
                    for file,a,b in PATTERN.findall(col):
                        result.update(k for k,x,y in spans[file] if x<=int(b or a) and int(a)<=y)
                    return " ".join(sorted(result))
                t=r.get("target") or r["target_span"]
                u=r.get("consumer") or r.get("consumer_span") or r["consumer_or_anchor"]
                a,b=hits(t),hits(u)
                where,reason="",""
                if a or b:
                    where,status,reason=assignments[key]
                    applied.add(key)
                    for k in where.split(","):
                        stages[k][status].append(f"{name}/{j}")
                else:
                    status="outside" if not PATTERN.search(t+u) else "no overlap"
                counts[status]+=1
                w.writerow([filename,j,r["id"],r.get("assessment") or r.get("grade") or r["comparison"],
                            a,b,where,status,reason])
    assert len(stages)==310 and len(applied)==30 and applied==assignments.keys() and counts.total()==125
    with (out/"argument-gaps.csv").open("w",newline="") as stream:
        w=csv.writer(stream,lineterminator="\n")
        w.writerow(["stage","part","context","trade","nearby","whole_application_at_stage"])
        for k,d in stages.items():
            w.writerow([k]+[" ".join(d[x]) for x in ("part","context","trade","nearby")]+["unverified"])
    print(dict(counts))
    print(Counter(tuple(x for x in ("part","context","trade","nearby") if d[x]) for d in stages.values()))


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    match(Path(sys.argv[1]))
