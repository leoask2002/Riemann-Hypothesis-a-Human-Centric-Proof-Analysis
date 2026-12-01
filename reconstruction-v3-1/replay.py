"""Replay the supplemental typed routes and exact elementary calculations."""
import argparse
import csv
import hashlib
import json
import math
import re
import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "reconstruction-v3"))

PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
V3_ARCHIVE = "b8b6294933dd685f983d26064a041bdc62045499fa776f8c57c4206f43147098"
EXPORTS = list(range(1022210, 1022215))
ANCHORS = [541450, 543958, 543879, 532846, 14194, 553879, 553881, 553887,
           514602, 514607, 932719, 932732, 933514, 933521, 500723, 500724, 500262,
           475433, 475689, 475690, 511949, 511965, 511768, 511795, 512114,
           475436, 475198, 475612, 511432, 511737, 500574]


@lru_cache(maxsize=None)
def monomials(weight, single, double):
    coeffs=[1]+[0]*weight
    for step in [1]*single+[2]*double:
        for i in range(step,weight+1):
            coeffs[i]+=coeffs[i-step]
    return coeffs[weight]


def mixed_controls():
    count=0
    for r,s,t,u in product(range(1,4),range(3),range(3),range(3)):
        a,b=r+s-1,t+u
        for off in range(4):
            d0,d1,d2=a+2+off,b+2+off,3+off
            v=0
            for i,j,k in product(range(a+1),range(b+1),range(2)):
                p,q=2*(d0-i)+4*(d2-k),2*(d1-j)+2*(d2-k)
                v+=((-1)**(i+j+k)*math.comb(a,i)*math.comb(b,j)*
                    monomials(p,r,s)*monomials(q,t+1,u+1))
            assert v==2**(r-1+t)
            count+=1
    return count


def mathematical_controls():
    fourth_powers = 0
    for k in range(1, 501):
        assert (k + 1) ** 4 - k ** 4 <= 15 * k ** 3
        assert Fraction((k + 1)**4 - (k - 1)**4, k**4) == Fraction(8,k) + Fraction(8,k**3)
        fourth_powers += 1
    for n in range(1, 501):
        d = 8*n*n + 14
        assert (d//2) >= n and Fraction(d//2,2) - 2*n*n >= 3 and d > 2*n
    for order in range(1, 501):
        assert 1 - Fraction(order-1, 3*order+1) > 0
    p, q = -5, 1
    disc = -4*p**3-27*q**2
    assert disc == 11*43 == 473 and disc % 3 == 2 and all(t**3+p*t+q for t in [-1,1])
    assert math.isqrt(disc)**2 != disc
    for exponents in [[], [1], [2,4,7], [1,1,1], [8], [1,2,3,4,5]]:
        a, previous = 0, 0
        while True:
            a += 1
            size_log = sum(min(a,e) for e in exponents)
            if size_log == previous:
                break
            previous = size_log
        assert a == max(exponents, default=0)+1 and previous == sum(exponents)
    return {"fourth_power_pairs":fourth_powers,"dimension_checks":500,"cyclic_weights":500,
            "cubic_discriminant":disc,"torsion_stopping_controls":6,"mixed_multiplicities":mixed_controls()}


def supplement_routes():
    from route_audit import connect, find_paths, incoming, lines
    from inspect_release import index
    database = connect()
    count = database.execute("select count(*) from nodes").fetchone()[0]
    starts, premises = incoming(database, count)
    targets = EXPORTS + [532846, 514691, 553887, 511795, 500262, 512114, 499756, 500574, 502100, 511737]
    found = {}
    for end in targets:
        paths = find_paths(end, set(ANCHORS) - {end}, starts, premises)
        for (begin, finish), path in paths.items():
            masks = [database.execute("select kind_mask from edges where prerequisite=? and consumer=?",
                                      pair).fetchone()[0] for pair in zip(path,path[1:])]
            found[f"{begin}>{finish}"] = {"nodes":path, "edge_masks":masks}
    headers = {}
    for n in sorted(set(ANCHORS + targets) | {n for route in found.values() for n in route["nodes"]}):
        row = database.execute("select name,file,line from nodes where id=?", (n,)).fetchone()
        headers[str(n)] = {**dict(row), "source_line":lines(row["file"])[row["line"]-1]}
    urls = re.compile(r'https://github\.com/leanprover-community/riemann-hypothesis/blob/([^/]+)/src/([^\s)#]+)(?:#L(\d+)(?:-L(\d+))?)?')
    locators = {}
    for doc in sorted(HERE.glob("*.md")):
        for pin, file, start, end in urls.findall(doc.read_text(encoding="utf-8")):
            file = unquote(file)
            assert pin == PIN and "lean/src/" + file in index, (doc.name,file)
            number = int(start or 1)
            body = lines(file)
            assert 1 <= number <= int(end or number) <= len(body)
            locators.setdefault(f"{file}#{number}", {"line":body[number-1], "reports":[]})["reports"].append(doc.name)
    reachable = {str(n):[end for end in EXPORTS if found.get(f"{n}>{end}",{}).get("nodes")] for n in ANCHORS}
    assert all(v == EXPORTS for v in reachable.values()), reachable
    return {"pin":PIN,"declarations":count,"export_reachability":reachable,"routes":found,"headers":headers,
            "source_locators":locators}


def check_ledger():
    prev = ROOT / "reconstruction-v3"
    assert hashlib.sha256((prev/"rh-historical-reconstruction-v3.zip").read_bytes()).hexdigest() == V3_ARCHIVE
    old = {}
    for table in ["operations","junctions"]:
        with (prev/f"{table}-v3.csv").open(encoding="utf-8-sig",newline="") as f:
            frozen=list(csv.DictReader(f))
        with (HERE/f"{table}-v31.csv").open(encoding="utf-8-sig",newline="") as f:
            current=list(csv.DictReader(f))
        assert [r["id"] for r in current] == [r["id"] for r in frozen]
        for prior, now in zip(frozen,current):
            assert all(now[k] == v for k,v in prior.items()), prior["id"]
            if prior["id"] != "G06":
                assert now["v31_decision"] == prior["v3_decision"],prior["id"]
            else:
                assert (prior["v3_decision"],now["v31_decision"]) == ("open","derived")
        reported=json.loads((HERE/"scoreboard.json").read_text())[table]
        assert Counter(r["v31_decision"] for r in current)==reported
        old.update({r["id"]:r for r in frozen if r["v3_decision"]=="open"})
    with (HERE/"open-crosswalk.csv").open(encoding="utf-8-sig",newline="") as f:
        new = list(csv.DictReader(f))
    assert set(old) == {r["id"] for r in new} and len(new) == 14
    for r in new:
        assert r["v3_anchors"] == old[r["id"]]["v3_pinned_anchor_ids"] and r["decision"] in {"open","derived"}
        for report in r["reports"].split("|"):
            assert (HERE/report).is_file(), report
    with (HERE/"additional-operations-v31.csv").open(encoding="utf-8-sig",newline="") as f:
        extra=list(csv.DictReader(f))
    with (prev/"additional-operations-v3.csv").open(encoding="utf-8-sig",newline="") as f:
        assert extra[:1]==list(csv.DictReader(f))
    assert [r["id"] for r in extra]==["R06","R07","R08"]
    score=json.loads((HERE/"scoreboard.json").read_bytes())
    assert Counter(score["operations"])+Counter(r["status"] for r in extra)==score["expanded_operations"]
    routes=json.loads((HERE/"routes.json").read_bytes())
    assert routes["pin"]==PIN
    assert {int(i) for i in routes["export_reachability"]}==set(ANCHORS)
    for i in ANCHORS:
        assert routes["export_reachability"][str(i)]==EXPORTS
        for j in EXPORTS:
            edge=routes["routes"][f"{i}>{j}"]
            nodes=edge["nodes"]
            assert nodes[0]==i and nodes[-1]==j and len(edge["edge_masks"])==len(nodes)-1
            assert set(edge["edge_masks"])<={1,2,3}
    return dict(Counter(r["decision"] for r in new))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--routes", action="store_true", help="rebuild witnesses with the compiled graph and extracted release")
    parser.add_argument("--ledger", action="store_true", help="check the crosswalk alongside the frozen v3 pack")
    args = parser.parse_args()
    print(json.dumps(mathematical_controls()))
    if args.ledger:
        print("Version 3 open rows, classified in this supplement:", check_ledger())
    if args.routes:
        payload = supplement_routes()
        (HERE/"routes.json").write_text(json.dumps(payload,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf-8")
        print(json.dumps(payload["export_reachability"]))
        print("Pinned source locators:",len(payload["source_locators"]))
