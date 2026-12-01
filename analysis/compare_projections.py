"""Compare pinned source locations across two graph conventions; select dominator bridges."""
import argparse
import csv
import gzip
import heapq
import json
from pathlib import Path


def scan(primary, shore, dataset):
    with (primary/"leaders.csv").open(encoding="utf-8",newline="") as f:
        candidates=list(csv.DictReader(f))
    # Private names alone are ambiguous. File and normalized name must both agree.
    by_key={}
    for x in candidates:
        k=(x["name"],"src/"+x["file"])
        by_key.setdefault(k,[]).append(x)
    matches=[]
    with gzip.open(shore/"all.tsv.gz","rt",encoding="utf-8",newline="") as f:
        for y in csv.DictReader(f,delimiter="\t"):
            if y["vertex"]!="decl":
                continue
            found=by_key.get((y["name"],y["file"]),[])
            if len(found)!=1:
                continue
            x=found[0]
            matches.append({"name":y["name"],"file":y["file"],"pr_line":x["line"],"shore_line":y["line"],
                            **{tag+key:v[key] for tag,v in (("pr_",x),("shore_",y))
                               for key in ("direct","w2","w3","w4")}})
    with (shore/"matched_leaders.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(matches[0]));w.writeheader();w.writerows(sorted(matches,key=lambda x:-int(x["pr_direct"])))
    with gzip.open(dataset/"dominators.tsv.gz","rt",encoding="utf-8",newline="") as f:
        r=csv.DictReader(f,delimiter="\t")
        eligible=(x for x in r if x["node_type"]=="decl")
        ranked=heapq.nsmallest(100,eligible,key=lambda x:(-int(x["sub_decls"]),x["decl"],x["file"]))
    with (shore/"dominator_bridges.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(ranked[0]));w.writeheader();w.writerows(ranked)
    print(json.dumps({"unique_location_matches":len(matches),"primary_candidates":len(candidates),
                      "largest_dominator_subtrees":[(x["decl"],x["sub_decls"],x["sub_lines"]) for x in ranked[:6]]}))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("primary",type=Path);p.add_argument("shore",type=Path);p.add_argument("input",type=Path)
    a=p.parse_args();scan(a.primary,a.shore,a.input)
