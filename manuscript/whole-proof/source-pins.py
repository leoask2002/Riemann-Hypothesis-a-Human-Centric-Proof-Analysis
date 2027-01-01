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
TABLES=['transfers-sixteen','g31-sixteen','odd-sixteen','copy-sixteen','wider-sixteen']
pins.FILES=TABLES+['source-evidence']
pins.ALLOWED.update({'isabelle-prover/mirror-isabelle','leanprover/lean4','james-shore/rh-proof-dependencies','ImperialCollegeLondon/FLT',
    'tsurugi18/V5A10','holdenlee/number-theory','b-mehta/maths-notes','Name-Kompsky/tripos'})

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
            if repo=="leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis":
                assert rev=="50969f98bbba9673f5d482eccff697c21f487a82"
                digests={
                    "manuscript/trace/wider.json":"fd7816082eecba42f895b7ddd7cf411abf37fba130930a87d11033801520d1f3",
                    "manuscript/v2/ideas/chapters/S01-S10.md":"0f4e8d706196885a2b79cb9e8068ea4cd4819fb00ef63cc9374f5aa9c2e856cc"}
                assert path in digests
                data=(HERE.parents[1]/path).read_bytes()
                assert pins.sha(data)==digests[path]
            else:data=pins.get(repo,rev,path,original,cache)
            seen[key]=(pins.sha(data),data.split(b"\n"))
        digest,lines=seen[key]
        assert 1<=lo<=hi<=len(lines)-int(not lines[-1]),url
        part=b"\n".join(lines[lo-1:hi])
        assert part.strip()
        yield [note,url,digest,pins.sha(part)]


def verify(*args):
    with (HERE/"receipts"/"source-pins.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1] for r in saved}
    placements=[]
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            placements.extend(csv.DictReader(f))
    assert len(placements)==11 and [r["id"] for r in placements if r["assessment"]=="W"]==["J24"]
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
