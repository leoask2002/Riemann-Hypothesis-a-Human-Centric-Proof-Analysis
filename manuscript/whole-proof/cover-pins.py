"""Validate applications and file ranges in both Lean snapshots and historical sources."""
import csv
import re
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
import sys
from variants import REV

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("pins",HERE/"second-pins.py")
pins=module_from_spec(spec)
spec.loader.exec_module(pins)
pins.FILES="wider-audit cover prime-next period-next outside mark-inputs two-lifts row-inputs".split()
pins.ALLOWED.update({"AlexenderSokolov/cross-theory-formal-database","sagemath/sage",
    "leanprover-community/sphere-eversion","ImperialCollegeLondon/FLT",
    "leanprover-community/mathlib-tools","isabelle-prover/mirror-isabelle"})

TABLES=["row","further","outside","additional"]


def references():
    yield from pins.references()
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            for row in csv.DictReader(f):
                for key in ("target","consumer","step","application"):
                    local=re.fullmatch(r"(cover(?:-check)?\.cpp)#L(\d+)-L(\d+)",row[key])
                    if local:
                        assert row["id"]=="Audit covers" and key in ("target","consumer")
                        path,lo,hi=local.groups()
                        yield (name+"-uses",row[key],"local","this revision",path,int(lo),int(hi))
                        continue
                    m=pins.PATTERN.fullmatch(row[key])
                    assert m,row[key]
                    repo,rev,path,lo,hi=m.groups()
                    yield (name+"-uses",m.group(),repo,rev,path,int(lo),int(hi or lo))


def records(original,shorter,cache):
    cache.mkdir(exist_ok=True,parents=True)
    seen={}
    for note,url,repo,rev,path,lo,hi in sorted(set(references())):
        key=(repo,rev,path)
        if key not in seen:
            if repo=="local":
                data=(HERE/path).read_bytes()
            elif repo=="lsernau/grh-lean":
                assert rev==REV and ".." not in path.split("/") and not path.startswith("/")
                data=(shorter/path).read_bytes()
            elif repo=="leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis":
                assert rev in {"e6803bf71a7dda5344107d9b9258b145ceee00af","b06ff6a84ac0d7c5124739227238281e86ac42fe"}
                assert ".." not in path.split("/") and not path.startswith("/")
                data=(HERE.parents[1]/path).read_bytes()
            else:
                data=pins.get(repo,rev,path,original,cache)
            seen[key]=(pins.sha(data),data.split(b"\n"))
        digest,lines=seen[key]
        assert 1<=lo<=hi<=len(lines)-int(not lines[-1]),url
        part=b"\n".join(lines[lo-1:hi])
        assert part.strip()
        yield [note,url,digest,pins.sha(part)]


def verify(*args):
    with (HERE/"receipts"/"cover-pins.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1] for r in saved}
    placements=[]
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            placements.extend(csv.DictReader(f))
    assert len(placements)==15 and sum(r["assessment"]=="W" for r in placements)==3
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
