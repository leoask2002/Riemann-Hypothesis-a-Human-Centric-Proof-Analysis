"""Source, arithmetic and finite matrix checks for the historical addendum."""
import argparse
import csv
import hashlib
import json
import math
import re
import sys
from collections import Counter
from itertools import product
from pathlib import Path
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
BASE_SHA = "d20bf67cb788828d17b230bfe3e67057930613c81c98c7921385a816aa0be9a0"
EXPORTS = list(range(1022210, 1022215))
ANCHORS = [500724, 500723, 475689, 475198, 374216, 766838, 769981, 769999,
           770003, 770007, 797542, 777570, 777572, 777642, 776573, 427135, 553204,
           559048, 559049, 21884, 408336, 408337, 408291, 407285, 411175,
           404936, 411490, 409457, 407851, 760100, 895201, 895266, 21883,
           355378, 357683, 553879, 553888, 553890, 553891, 553892, 553921, 555044,
           365697, 365699, 361117, 370192, 408334, 407843, 407838, 773447, 66978]
ALTERNATE_INTERFACES = {797542, 777570, 777572, 777642, 355378, 357683, 553921}


def arithmetic_checks():
    # The Frobenius eigenvalue is certified separately by PARI in the historical note.
    pari = json.loads((HERE / "pari-replay.json").read_bytes())
    assert hashlib.sha256((HERE / pari["input"]).read_bytes()).hexdigest() == pari["input_sha256"]
    assert pari["stdout_rows"] == [[32706961,171,[57,3],1],[3011,7],[4903,11],[2927,11],[7,11,0]]
    assert 7 * 19 * 43 == 5719 and 5719**2 == 32706961
    assert (3011 % 301, pow(3011, -6, 19), pow(3011, -12, 19)) == (1, 7, 11)
    assert 171 == 9*19 and 3 * 57 == 171 and 7**3 % 19 == 1 and 7 != 1
    assert all(e % 18 == 6 and (2*e) % 18 != 0 for e in range(6, 1800, 18))
    matrices = 0
    meshes = 0
    for p in (5, 7):
        # GL_2(Z_p) need not act trivially modulo p. Test all residue matrices
        # under a simultaneous shear and exchange of the source and target bases.
        for a, b, c, d in product(range(p), repeat=4):
            new = ((a+c) % p, (a+b+c+d) % p, c % p, (c+d) % p)
            back = ((new[0]-new[2]) % p,
                    (new[1]-new[0]+new[2]-new[3]) % p,
                    new[2], (new[3]-new[2]) % p)
            assert back == (a, b, c, d)
            matrices += 1
        for A, B in product(range(1,4), range(1,3)):
            for s in range(A+1):
                sizes = Counter(i % p**(A-s) for i in range(p**(A+B)))
                assert len(sizes) == p**(A-s) and set(sizes.values()) == {p**(B+s)}
                meshes += 1
    for b, c in product(range(1,14),range(11)):
        count=b*sum(range(1,c+1))+sum(k-i-1 for k in range(1,c+1) for i in range(k))
        assert count==b*math.comb(c+1,2)+math.comb(c+1,3)
    for m in range(2,16,2):
        k=m+4
        t=4*m+9
        ranks=[k+j*(t+1) for j in range(m+1)]
        assert sum(a*b for a,b in zip(ranks,ranks[1:]))<=m*ranks[-1]**2
    return dict(residue_matrix_transports=matrices,mesh_multiplicities=meshes,
                closed_form_counts=143,rank_sums=7,positive_weight_checks=100)


def rebuild_routes():
    sys.path.insert(0,str(ROOT/"reconstruction-v3"))
    from route_audit import connect, find_paths, incoming, lines
    from inspect_release import index
    db=connect()
    n=db.execute("select count(*) from nodes").fetchone()[0]
    starts,prior=incoming(db,n)
    routes={}
    for target in EXPORTS:
        for (anchor,end),path in find_paths(target,set(ANCHORS),starts,prior).items():
            masks=[db.execute("select kind_mask from edges where prerequisite=? and consumer=?",
                              pair).fetchone()[0] for pair in zip(path,path[1:])]
            routes[f"{anchor}>{end}"]={"nodes":path,"type_body_masks":masks}
    locators={}
    rx=re.compile(r"https://github\.com/leanprover-community/riemann-hypothesis/blob/([^/]+)/src/([^\s)#]+)(?:#L(\d+)(?:-L(\d+))?)?")
    for doc in sorted(HERE.glob("*.md")):
        for pin,relative,start,end in rx.findall(doc.read_text(encoding="utf-8")):
            name=unquote(relative)
            assert pin==PIN and "lean/src/"+name in index,(doc.name,name)
            body=lines(name)
            a,b=int(start or 1),int(end or start or 1)
            assert 1<=a<=b<=len(body),(doc.name,name,a,b)
            locators.setdefault(f"{name}#{a}",{"first_line":body[a-1],"reports":[]})["reports"].append(doc.name)
    desc={}
    for anchor in ANCHORS:
        row=db.execute("select name,file,line from nodes where id=?",(anchor,)).fetchone()
        desc[str(anchor)]={**dict(row),"first_line":lines(row["file"])[row["line"]-1]}
    return dict(release=PIN,nodes=n,anchors=desc,routes=routes,locators=locators)


def validate_routes(r):
    assert set(map(int,r["anchors"]))==set(ANCHORS) and r["release"]==PIN
    assert set(r["routes"])=={f"{a}>{e}" for a in ANCHORS for e in EXPORTS}
    for key,value in r["routes"].items():
        a,e=map(int,key.split(">"))
        path=value["nodes"]
        masks=value["type_body_masks"]
        if a in ALTERNATE_INTERFACES:
            assert path==[] and masks==[],(a,e)
            continue
        assert (path[0],path[-1])==(a,e) and len(path)==len(masks)+1
        assert set(masks)<={1,2,3}
    return {"anchor_export_pairs":len(r["routes"]),
            "positive_routes":sum(bool(v["nodes"]) for v in r["routes"].values()),
            "absent_routes_from_alternate_interfaces":len(ALTERNATE_INTERFACES)*len(EXPORTS),
            "source_locators":len(r["locators"])}


def validate_ledger():
    with (HERE/"ledger.csv").open(encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
    by={r["id"]:r for r in rows}
    assert len(by)==len(rows)
    old=ROOT/"reconstruction-v3-1"
    baseline={}
    for fn,t,decision in [("operations-v31","operation","v31_decision"),
                          ("additional-operations-v31","operation","status"),
                          ("junctions-v31","junction","v31_decision")]:
        with (old/(fn+".csv")).open(encoding="utf-8-sig",newline="") as f:
            for r in csv.DictReader(f):
                baseline[r["id"]]=(t,r[decision])
    assert set(baseline)==set(by)
    for k,(kind,decision) in baseline.items():
        row=by[k]
        assert row["kind"]==kind and row["v31"]==decision
        if row["v32"]!=decision:
            assert decision=="open" and row["v32"]=="derived" and row["evidence"]
        for filename in filter(None,row["evidence"].split("|")):
            assert (HERE/filename).is_file(),filename
    return {kind:dict(Counter(r["v32"] for r in rows if r["kind"]==kind)) for kind in ("operation","junction")}


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--graph",action="store_true",help="rebuild from original compiled database and source")
    ap.add_argument("--ledger",action="store_true",help="compare complete ledger to extracted edition 3.1")
    args=ap.parse_args()
    file=HERE/"routes.json"
    if args.graph:
        routes=rebuild_routes()
        validate_routes(routes)
        file.write_text(json.dumps(routes,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    checks=arithmetic_checks() | validate_routes(json.loads(file.read_bytes()))
    if args.ledger:
        checks["ledger"]=validate_ledger()
    print(json.dumps(checks,sort_keys=True))
