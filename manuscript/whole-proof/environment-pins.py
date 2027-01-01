"""Validate applications and file ranges in the release, the audit notes and historical sources."""
import csv
import re
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("pins",HERE/"second-pins.py")
pins=module_from_spec(spec)
spec.loader.exec_module(pins)
pins.FILES="budget-fifteen cost-fifteen end-combined j26-second location".split()
pins.ALLOWED.update({"PyPortfolio/PyPortfolioOpt","isabelle-prover/mirror-afp-devel",
    "SunShijunOvO/Karatsuba-Basic-Analytic-Number-Theory","tsurugi18/V5A10",
    "fje/Riemann-Zeta-Function-The-Critical-Strip","fje/Riemann-Zeta-Function-The-Functional-Equation"})

TABLES=["budget-fifteen","end-combined","j26-second","location","cutoff"]


def references():
    yield from pins.references()
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            for row in csv.DictReader(f):
                for key in ("target","consumer","step","application"):
                    local=re.fullmatch(r"(cost-fifteen\.(?:md|py))#L(\d+)-L(\d+)",row[key])
                    if local:
                        assert name=="cutoff" and key in ("target","consumer")
                        path,lo,hi=local.groups()
                        yield (name+"-uses",row[key],"local","same review",path,int(lo),int(hi))
                        continue
                    m=pins.PATTERN.fullmatch(row[key])
                    assert m,row[key]
                    repo,rev,path,lo,hi=m.groups()
                    yield (name+"-uses",m.group(),repo,rev,path,int(lo),int(hi or lo))


def records(original,cache):
    cache.mkdir(exist_ok=True,parents=True)
    seen={}
    for note,url,repo,rev,path,lo,hi in sorted(set(references())):
        key=(repo,rev,path)
        if key not in seen:
            data=(HERE/path).read_bytes() if repo=="local" else pins.get(repo,rev,path,original,cache)
            seen[key]=(pins.sha(data),data.split(b"\n"))
        digest,lines=seen[key]
        assert 1<=lo<=hi<=len(lines)-int(not lines[-1]),url
        part=b"\n".join(lines[lo-1:hi])
        assert part.strip()
        yield [note,url,digest,pins.sha(part)]


def verify(*args):
    with (HERE/"receipts"/"environment-pins.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1] for r in saved}
    placements=[]
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            placements.extend(csv.DictReader(f))
    assert len(placements)==10 and [r["id"] for r in placements if r["assessment"]=="W"]==["J26","J26"]
    for r in placements:
        assert r["assessment"] in {"W","C"}
        assert all(r.values()) and r["date"]<"2026-11-20" and r["independent"]=="unverified"
        for k in ["target","consumer","application","step"]:
            assert r[k] in urls,(r["id"],k)
        assert r["version"]==r["application"].split("/blob/")[1].split("/")[0],r["id"]
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len({v[2] for v in saved}),"file hashes")
    print(len(placements),"earlier applications")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:]))
