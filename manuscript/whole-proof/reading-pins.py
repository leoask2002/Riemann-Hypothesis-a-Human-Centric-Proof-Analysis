"""Validate applications and file ranges in the release, the audit notes and historical sources."""
import csv
import json
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("pins",HERE/"second-pins.py")
pins=module_from_spec(spec)
spec.loader.exec_module(pins)
TABLES=['kummer-nineteen','loss-nineteen','mark-nineteen','strip-nineteen']
pins.FILES=TABLES+['scale-nineteen','meet-nineteen','two-readings','reading-replay']
pins.ALLOWED.update({'sagemath/sage','NicolasBillerey/xrrdp','cvxpy/cvxpy','holdenlee/number-theory',
    'AlexenderSokolov/cross-theory-formal-database','SunShijunOvO/Karatsuba-Basic-Analytic-Number-Theory'})


def get(repo,rev,path,original,cache):
    if repo=='leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis':
        assert rev=='50969f98bbba9673f5d482eccff697c21f487a82'
        assert path.startswith("analysis/") and ".." not in path.split("/")
        return (HERE.parents[1]/path).read_bytes()
    return pins.get(repo,rev,path,original,cache)


def references():
    yield from pins.references()
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            for row in csv.DictReader(f):
                for key in ("target","consumer","step","application"):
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
            data=get(repo,rev,path,original,cache)
            seen[key]=(pins.sha(data),data.split(b"\n"))
        digest,lines=seen[key]
        assert 1<=lo<=hi<=len(lines)-int(not lines[-1]),url
        part=b"\n".join(lines[lo-1:hi])
        assert part.strip()
        yield [note,url,digest,pins.sha(part)]


def verify(*args):
    with (HERE/"receipts"/"reading-pins.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    for url,sha in [(r[1],r[2]) for r in saved if '/source0.tex#' in r[1]]:
        repo,rev,path,*_=pins.PATTERN.fullmatch(url).groups()
        meta=json.loads(get(repo,rev,path.replace("source0.tex","provenance.json"),*args))
        assert meta["primary"]["source_sha256"]==sha and meta["retrieved_at"]=="2026-10-05"
        assert meta["source_id"].split(":")[1] in {"2507.21339v4","2312.09301v2","2411.18661v4"}
    urls={r[1] for r in saved}
    placements=[]
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            placements.extend(csv.DictReader(f))
    assert len(placements)==8 and [r["id"] for r in placements if r["assessment"]=="W"]==["A19"]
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
