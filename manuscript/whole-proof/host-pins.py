"""Validate host and trace comparisons and file ranges in both Lean snapshots and historical sources."""
import csv
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
import sys
from variants import REV

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("pins",HERE/"second-pins.py")
pins=module_from_spec(spec)
spec.loader.exec_module(pins)
pins.FILES="host-transfer trace-cost dyadic-cost analytic-checks host-history frame-use".split()
pins.ALLOWED.update({"JohnCremona/ecdata","sagemath/sage"})


def records(original,shorter,cache):
    cache.mkdir(exist_ok=True,parents=True)
    seen={}
    for note,url,repo,rev,path,lo,hi in sorted(set(pins.references())):
        key=(repo,rev,path)
        if key not in seen:
            if repo=="lsernau/grh-lean":
                assert rev==REV and ".." not in path.split("/") and not path.startswith("/")
                data=(shorter/path).read_bytes()
            elif repo=="leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis":
                assert rev=="40d11e896b74db9d2f9c0fad2c665eb7aee93550"
                assert path=="manuscript/whole-proof/g08-signed.md"
                data=(HERE/"g08-signed.md").read_bytes()
            else:
                data=pins.get(repo,rev,path,original,cache)
            seen[key]=(pins.sha(data),data.split(b"\n"))
        digest,lines=seen[key]
        assert 1<=lo<=hi<=len(lines)-int(not lines[-1]),url
        part=b"\n".join(lines[lo-1:hi])
        assert part.strip()
        yield [note,url,digest,pins.sha(part)]


def verify(*args):
    with (HERE/"receipts"/"host-pins.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1] for r in saved}
    with (HERE/"host-uses.csv").open(newline="") as f:
        placements=list(csv.DictReader(f))
    for r in placements:
        assert all(r.values()) and r["date"]<"2026-11-20" and r["independent"]=="unverified"
        for k in ["target","consumer","application","step"]:
            assert r[k] in urls,(r["id"],k)
        assert r["version"]==r["application"].split("/blob/")[1].split("/")[0]
    print(len(saved),"note-range pairs,",len(urls),"pinned URLs,",len({v[2] for v in saved}),"file hashes")
    print(len(placements),"host and trace comparisons")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:]))
