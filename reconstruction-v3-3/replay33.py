"""Replay the historical edition without using the five endpoints as premises."""
import argparse
import csv
import hashlib
import json
import math
import re
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
EXPORTS = list(range(1022210, 1022215))
ANCHORS = {
    361117, 903823, 560084, 560085, 370192, 365697, 365699, 21883, 21884,
    407282, 409457, 408336, 407851, 411175, 212192, 228114, 359039, 408804,
    409106, 409107, 408334, 400926, 761091, 554318, 559048, 559049, 557642,
    557694, 556533, 557099, 559311, 500724, 488532, 471192, 489163,
    773447, 797542, 355378,
}
EXCLUDED = {797542, 355378}


def gauss_tests():
    count = 0
    for p in (3, 5, 7):
        nonsquare = next(x for x in range(2, p) if pow(x, (p-1)//2, p) == p-1)
        for r in range(1, 4):
            mod = p**r
            stride = mod//p
            # Count all terms of the sum as a polynomial in a primitive mod-th root.
            # Reduction by Phi_{p^r}(X) gives the exact algebraic integer.
            for c in (1, p-1):
                counts = [0] * mod
                for x, y in product(range(mod), repeat=2):
                    counts[c*(x*x-nonsquare*y*y) % mod] += 1
                reduced = [counts[i]-counts[(p-1)*stride+i % stride]
                           for i in range((p-1)*stride)]
                assert reduced == [(-p)**r] + [0]*(len(reduced)-1)
                count += 1
    return count


def scalar_tests():
    split = 0
    for m in (2, 3, 4):
        for x, z, y, h, t, s in product(range(m), repeat=6):
            phase = (1-s)*x*z + t*z + (1-s)*y*h + (t+x)*h
            target = (1-s)*(x+y)*(z+h) + t*(z+h) + s*x*h - (1-s)*y*z
            assert (phase-target) % m == 0
            split += 1
    parity = 0
    for a, b in product(range(11), repeat=2):
        exps = [y-x for x in (a, -a) for y in (b, -b)]
        assert sum(max(0, v) for v in exps) == 2*max(a,b)
        parity += 1
    T = 3*10**12
    # Lower exponential partial sums verify log T < 29 and log(2pi) < 2 using pi < 22/7.
    assert sum(Fraction(29**j, math.factorial(j)) for j in range(100)) > T
    assert sum(Fraction(2**j, math.factorial(j)) for j in range(8)) > Fraction(44,7)
    assert 134**8 > 10**17
    assert Fraction(1,10)+Fraction(1,5)+Fraction(120,T)*134*10**8 < 1
    assert Fraction(1,10)+Fraction(1,5)+Fraction(120,T)*10**10 < 1
    # Outward bounds for the pinned order-two observable on two adjacent intervals.
    for lower_root, upper_root, ceiling in [
        (10, 100, Fraction(392,1000)),
        (100, 3163000, Fraction(94,100)),
    ]:
        zeta = Fraction(1,10) + Fraction(184,100*lower_root) + Fraction(4*upper_root,10**11)
        beta = Fraction(62,100) + Fraction(13,10*lower_root) + Fraction(40*upper_root,25000000)
        assert zeta + beta/7 < ceiling
    assert pow(169,14,43) != 1 and pow(169,6,19) == 7
    assert (1+7+11) % 19 == 0
    from eisenstein_test import search
    assert search() == []
    matrices = json.loads((HERE/"trace-matrices.json").read_bytes())
    T = list(zip(*matrices["T13_mod_6859_columns"]))
    U = list(zip(*matrices["T19_mod_19_columns"]))
    n=len(T)
    def matrix_product(A,B):
        return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
    def rank(A):
        B = [[x%19 for x in row] for row in A]
        i=0
        for j in range(n):
            pivot=next((k for k in range(i,len(B)) if B[k][j]),None)
            if pivot is None:
                continue
            B[i],B[pivot]=B[pivot],B[i]
            inv=pow(B[i][j],-1,19)
            for k in range(i+1,len(B)):
                scale=inv*B[k][j]%19
                B[k]=[(u-scale*v)%19 for u,v in zip(B[k],B[i])]
            i+=1
        return i
    T2=matrix_product(T,T)
    R=[[11*T2[i][j]+23*13**12*(i==j) for j in range(n)] for i in range(n)]
    det=0
    for perm in permutations(range(n)):
        inversions=sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        det+=(-1)**inversions*math.prod(R[i][perm[i]]%6859 for i in range(n))
    assert det%361==0 and det%6859!=0 and rank(R)==5 and rank(R+U)==7
    UT,TU=matrix_product(U,T),matrix_product(T,U)
    assert all((UT[i][j]-TU[i][j])%19==0 for i,j in product(range(n),repeat=2))
    return dict(exact_cyclic_gauss_sums=gauss_tests(), split_cocycles=split,
                even_hom_lengths=parity, certified_window_upper_ends=["10^20","10^27"],
                order_two_window=[100,10**13], marked_frobenius_norm=169, positive_progression=[6,18],
                trace_determinant_mod_6859=det%6859, ordinary_kernel_dimension=2)


def rebuild_graph():
    sys.path.insert(0, str(ROOT / "reconstruction-v3"))
    from route_audit import connect, find_paths, incoming, lines
    from inspect_release import index
    db = connect()
    n = db.execute("select count(*) from nodes").fetchone()[0]
    start, previous = incoming(db,n)
    routes = {}
    for target in EXPORTS:
        for (node,end), path in find_paths(target,ANCHORS,start,previous).items():
            edges = [db.execute("select kind_mask from edges where prerequisite=? and consumer=?",pair).fetchone()[0]
                     for pair in zip(path,path[1:])]
            routes[f"{node}>{end}"] = {"nodes":path,"type_body":edges}
    locators = {}
    for f in sorted(HERE.glob("*.md")):
        for pin, rawfile, line, last in re.findall(
            r"github\.com/leanprover-community/riemann-hypothesis/blob/([^/]+)/src/([^\s)#]+)#L(\d+)(?:-L(\d+))?",
            f.read_text(encoding="utf-8")
        ):
            path = unquote(rawfile)
            assert pin == PIN and "lean/src/"+path in index, (f.name, path)
            body=lines(path)
            a,b = int(line), int(last or line)
            assert 1<=a<=b<=len(body),(f.name,path,a,b)
            item=locators.setdefault(f"{path}#L{a}-L{b}",{"first":body[a-1],"last":body[b-1],"reports":[]})
            if f.name not in item["reports"]:
                item["reports"].append(f.name)
    labels={i:dict(db.execute("select name,file,line from nodes where id=?",(i,)).fetchone()) for i in sorted(ANCHORS)}
    return {"release":PIN,"declarations":n,"anchors":labels,"routes":routes,"locators":locators}


def graph_checks(r):
    assert r["release"]==PIN
    assert set(r["routes"])=={f"{a}>{t}" for a in ANCHORS for t in EXPORTS}
    missing = []
    for key,v in r["routes"].items():
        a,t=map(int,key.split(">"))
        path=v["nodes"]
        if not path:
            missing.append(a)
            continue
        assert path[0]==a and path[-1]==t
        assert len(path)==len(v["type_body"])+1 and set(v["type_body"])<={1,2,3}
    assert set(missing)==EXCLUDED,(set(missing),EXCLUDED)
    return {"anchor_export_pairs":len(r["routes"]),"positive_paths":len(r["routes"])-len(missing),
            "absent_paths":len(missing),"pinned_locators":len(r["locators"])}


def ledger_checks():
    def read(p):
        with p.open(encoding="utf-8-sig",newline="") as f:
            rows=list(csv.DictReader(f))
        assert len({r["id"] for r in rows})==len(rows)
        return {r["id"]:r for r in rows}
    old=read(ROOT/"reconstruction-v3-2"/"ledger.csv")
    cur=read(HERE/"ledger.csv")
    assert len(cur)==100 and set(old)==set(cur)
    changed=[]
    for k,r in cur.items():
        assert all(old[k][c]==r[c] for c in old[k]),k
        if r["v33"]!=r["v32"]:
            changed.append(k)
        for report in r["v33_evidence"].split("|"):
            if report:
                assert (HERE / report).is_file(),report
    assert changed==["G49"],changed
    return {kind:dict(Counter(r["v33"] for r in cur.values() if r["kind"]==kind))
            for kind in ("operation","junction")}


def cyclotomic_unit_check():
    """Recompute the split-prime reductions used in the degree-57 bound."""
    from residue_minor import verify
    process = subprocess.run(
        [sys.executable, str(HERE / "positive-depth.py")],
        check=True, capture_output=True, text=True,
    )
    rows = [list(map(int, line.split())) for line in process.stdout.splitlines()]
    assert rows == [[1086611, 55, 0], [1303933, 55, 1]], rows
    return {"degree_57_unit_pivots": rows, "independent_minor_mod_361": verify()}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--graph",action="store_true")
    parser.add_argument("--ledger",action="store_true")
    args=parser.parse_args()
    file=HERE/"routes.json"
    if args.graph:
        file.write_text(json.dumps(rebuild_graph(),ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    checks=scalar_tests() | cyclotomic_unit_check() | graph_checks(json.loads(file.read_bytes()))
    if args.ledger:
        checks["ledger"]=ledger_checks()
    print(json.dumps(checks,sort_keys=True))
