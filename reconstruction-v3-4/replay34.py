"""Replay edition 3.4 against the frozen register and, optionally, the pinned graph."""
import argparse
import csv
import json
from fractions import Fraction
from itertools import permutations
from math import comb, factorial, prod, isqrt
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote
from earlier_records import verify as verify_records

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
PIN="40e56bab026552e089d7afcfeff08d2defb9c005"
EXPORTS=range(1022210,1022215)
ANCHORS={160485,226431,231713,554088,554079,554193,554174,554156,197453,135009,
         181412,556533,557099,557088,559311,559049,41703,53697,482677,482731,511487,
         500262,514691,514708,519471,557694,773447,797542,355378,1044165,1044173,149418,
         149419,263222,553405,553409,553411,138234,248030,101505,226131,
         694892,694902,694856,196903,901254,231712,101417,413945,226444,184985,399035,398230,
         176451,176452,99432,131935,131936,148420,553412,415121,415130,413486,413474}
NEG={355378,797542}
JOINS=[(231713,554088),(226431,554088),(160485,554088),(197453,135009),
       (135009,181412),(557099,559311),(557088,559311),(500262,511487),(482731,482677),
       (1044173,1044165),(1044165,149418),(101505,138234),(226131,248030),(248030,149418),
       (138234,149418),(149418,149419),(149419,263222),(263222,553405),(553405,554193),
       (694892,694856),(196903,694856),(694856,553405),(101417,231712),
       (99432,176451),(176452,553405),(131935,131936),(131936,553405),(553412,554193),
       (415121,413945),(415130,413945),(413486,413945),
       (181412,135009),(135009,197453),(197453,554079),(554079,556533),(556533,557099),
       (500262,500574),(511487,500574)]


def compiled_routes():
    sys.path.insert(0,str(ROOT/"reconstruction-v3"))
    from route_audit import connect, find_paths, incoming, lines
    from inspect_release import index
    db=connect()
    total=db.execute("select count(*) from nodes").fetchone()[0]
    markers,previous=incoming(db,total)
    links={}
    need={target:set(ANCHORS) for target in EXPORTS}
    for a,b in JOINS:
        need.setdefault(b,set()).add(a)
    for target, starts in need.items():
        for (a,b),path in find_paths(target,starts,markers,previous).items():
            masks=[db.execute("select kind_mask from edges where prerequisite=? and consumer=?",pair).fetchone()[0]
                   for pair in zip(path,path[1:])]
            links[f"{a}>{b}"]={"path":path,"type_body":masks}
    locations={}
    for f in sorted([*HERE.glob("*.md"),*(ROOT/"reconstruction-v3-4-companion").glob("*.md")]):
        matches=re.findall(r"github\.com/leanprover-community/riemann-hypothesis/blob/([^/]+)/src/([^\s)#]+)#L(\d+)(?:-L(\d+))?",f.read_text(encoding="utf-8"))
        for sha,raw,lo,hi in matches:
            file=unquote(raw)
            start,end=int(lo),int(hi or lo)
            assert sha==PIN and "lean/src/"+file in index,(f.name,file)
            source=lines(file)
            assert 1<=start<=end<=len(source),(f.name,file,start,end)
            loc=locations.setdefault(f"{file}#L{start}-L{end}",{"first":source[start-1],"last":source[end-1],"notes":[]})
            if f.name not in loc["notes"]:
                loc["notes"].append(f.name)
    labels={str(a):dict(db.execute("select name,file,line from nodes where id=?",(a,)).fetchone()) for a in ANCHORS}
    return {"pin":PIN,"decls":total,"anchors":labels,"paths":links,"locators":locations}


def verify_graph(data):
    assert data["pin"]==PIN and set(map(int,data["anchors"]))==ANCHORS
    expected={(a,t) for a in ANCHORS for t in EXPORTS}|set(JOINS)
    assert set(data["paths"])=={f"{a}>{b}" for a,b in expected}
    misses=[]
    for a,b in sorted(expected):
        item=data["paths"][f"{a}>{b}"]
        p=item["path"]
        if p:
            assert p[0]==a and p[-1]==b and len(item["type_body"])==len(p)-1
            assert set(item["type_body"])<={1,2,3}
        else:
            misses.append((a,b))
    for a in (559311,556533,557099,557088,482731,559049,197453,135009,181412):
        assert all((a,t) not in misses for t in EXPORTS),a
    assert all((a,t) in misses for t in EXPORTS for a in NEG)
    assert {p for p in JOINS if p in misses}=={(197453,135009),(135009,181412),(500262,511487)}
    return {"anchor_export_tests":len(ANCHORS)*len(EXPORTS),"join_tests":len(JOINS),
            "present":len(expected)-len(misses),"absent":len(misses),
            "absent_joins":[p for p in JOINS if p in misses],"source_locators":len(data["locators"])}


def arithmetic():
    # Rebuild the exact arithmetic from the checked source, including orientation.
    original=(HERE/"all-marks.md").read_text(encoding="utf-8")
    code=re.search(r"^\x60{3}python\n(.*?)^\x60{3}",original,re.M|re.S).group(1)
    with TemporaryDirectory(prefix="rh34-number-") as dest:
        f=Path(dest)/"bernoulli.py"
        f.write_text(code, encoding="utf-8")
        job=subprocess.run([sys.executable,str(f)],check=True,capture_output=True,text=True,cwd=dest)
    out=job.stdout.strip().splitlines()
    assert out[:4]==["7 1 11 17","7 -1 2 16","13 2 6 17","13 -2 15 5"],out
    higher=0
    def v2(x):
        return (x&-x).bit_length()-1
    for p in range(3,30001,2):
        if any(p%j==0 for j in range(3,isqrt(p)+1,2)):
            continue
        c=v2(p-1 if p%4==1 else p*p-1)
        m=2*c-3+(p.bit_length()-1)
        assert 2*(2**m)<=p*(p+1)**2
        higher+=1
    return {"bernoulli_tests":out,"dyadic_cutoffs":higher}


def determinant_checks():
    identities=0
    for D in range(1,14):
        for T in range(D+1,8*D+19):
            B=comb(T-1,D)
            b=sum(comb(D+j-1,D-1)*(T-j) for j in range(T-D))
            assert (D+1)*b==B*(T+D*(D+1))
            identities+=1
    def mul(p,q):
        res=[0]*(len(p)+len(q)-1)
        for i,u in enumerate(p):
            for j,v in enumerate(q):
                res[i+j]+=u*v
        return res
    def linpow(a,b,e):
        return [comb(e,i)*a**(e-i)*b**i for i in range(e+1)]
    def det(cols):
        return sum((-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
                   *prod(cols[i][p[i]] for i in range(len(cols))) for p in permutations(range(len(cols))))
    samples=0
    for a,b,c,d in [(2,3,4,9),(1,0,0,1),(-2,1,3,4),(-1,-2,2,4)]:
        cols=[mul(linpow(a,b,j),linpow(c,d,4-j)) for j in range(3)]
        cols.extend([mul(linpow(a,b,3),[1,0]),mul(linpow(a,b,3),[0,1])])
        assert abs(det(cols))==abs(a*d-b*c)**9
        samples+=1
    return {"jet_identities":identities,"projective_line_determinants":samples,
            "sum_error_coefficients":str(1+Fraction(5,7)+Fraction(3,14)+Fraction(1,2)+Fraction(19,2))}


def ledger():
    def read(p):
        with p.open(encoding="utf-8-sig",newline="") as f:
            return list(csv.DictReader(f))
    a=read(ROOT/"reconstruction-v3-3"/"ledger.csv")
    b=read(HERE/"ledger.csv")
    assert len(a)==len(b)==len({r["id"] for r in b})==100
    for x,y in zip(a,b):
        assert all(x[k]==y[k] for k in x) and y["v34"]==x["v33"]
        assert all((HERE/f).is_file() for f in y["v34_evidence"].split("|") if f)
    return json.loads((HERE/"scoreboard.json").read_bytes())


def checks():
    q=Fraction(369,20)
    assert sum(q**j/factorial(j) for j in range(71))>10**8
    assert Fraction(4,10**11)+2*(q+1)/750 < Fraction(52,1000)
    assert 2*(2*(1-Fraction(87,100))+Fraction(1,200)) < Fraction(55,100)
    roots=[(1,0),(18,0),(0,1),(0,18)]+[(u%19,v%19) for u in (-3,3) for v in (-3,3)]
    matches=[(u,v,w) for u in roots for v in roots for w in roots
             if (u[0]+v[0]+w[0])%19==3 and (u[1]+v[1]+w[1])%19==0]
    assert matches==[((1,0),(1,0),(1,0))]
    signs37=[pow(d%37,18,37) for d in (-7,-11,-43)]
    inert19=[pow(d%19,9,19) for d in (-7,-11,-43)]
    assert signs37==[1,1,36] and inert19==[18,18,18]
    # X^2=2X+1 in the quadratic extension of F_19.
    const,linear=1,0
    for _ in range(8):
        const,linear=linear%19,(const+2*linear)%19
    assert (const,linear)==(17,9)
    return {"historical":verify_records(json.loads((HERE/"earlier-records.json").read_bytes())),
            "integral":arithmetic(),"determinant":determinant_checks(),
            "boundary_tail_limit":0.052,"exceptional_prime_exponent":0.55,
            "rank_three_eighth_root_triples":len(roots)**3,"trace_three_matches":len(matches),
            "quadratic_signs_at_37":signs37,"negative_discriminants_at_19":inert19,
            "ledger":ledger(),"graph":verify_graph(json.loads((HERE/"routes.json").read_bytes()))}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--graph",action="store_true")
    args=p.parse_args()
    if args.graph:
        (HERE/"routes.json").write_text(json.dumps(compiled_routes(),ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(checks()))
