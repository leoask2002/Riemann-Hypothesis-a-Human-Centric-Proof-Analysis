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
TABLES=['antecedents-eighteen','column-eighteen','dual-eighteen','exterior-eighteen','host-eighteen']
pins.FILES=TABLES+['priority-arguments']
pins.ALLOWED.update({'sagemath/sage','isabelle-prover/mirror-isabelle','holdenlee/number-theory',
    'MichaelStollBayreuth/EulerProducts','andrewdoss/algorithms_illuminated','elifesciences/citerank',
    'erdOne/lean-AG-morphisms','hullarb/grank','networkit/networkit','nltk/nltk'})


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
    with (HERE/"receipts"/"argument-pins.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1] for r in saved}
    placements=[]
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            placements.extend(csv.DictReader(f))
    assert len(placements)==15 and [r["id"] for r in placements if r["assessment"]=="W"]==["A16","D10","D50"]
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
