"""Verify exact GitHub source spans used by the priority notes. Never execute retrieved content."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
FILES = ["g08-g14-history","g13","g13-a","g13-b","g13-history","g17","g31-history",
         "g31-basis","g31-smith","g31-pairs","j20-review"]
PATTERN = re.compile(r"https://github.com/([-\w.]+/[-\w.]+)/blob/([0-9a-f]{40})/([^#)\s]+)#L(\d+)(?:-L(\d+))?")
TABLE = HERE/"receipts"/"priority-pins.csv"


def referenced():
    spans = set()
    for name in FILES:
        content=(HERE/(name+".md")).read_text()
        for match in PATTERN.finditer(content):
            repo,rev,path,lo,hi=match.groups()
            spans.add((name,match.group(),repo,rev,path,int(lo),int(hi or lo)))
    return sorted(spans)


def get(repo,rev,path,lean,cache):
    key=(repo,rev,path)
    if key not in cache:
        if repo=="leanprover-community/riemann-hypothesis":
            assert rev=="40e56bab026552e089d7afcfeff08d2defb9c005" and path.startswith("src/")
            blob=(lean/path).read_bytes()
        elif repo=="leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis":
            assert rev=="73225c907db74ff63bd1974f9cbbe59dae559b1c"
            blob=(HERE.parents[1]/path).read_bytes()
        else:
            assert repo in {"leanprover-community/mathlib3","leanprover-community/mathlib4",
                "stacks/stacks-project","flintlib/flint","jrh13/hol-light","sagemath/sage"}
            url=f"https://raw.githubusercontent.com/{repo}/{rev}/{path}"
            with urlopen(url,timeout=45) as response:
                blob=response.read()
        cache[key]=hashlib.sha256(blob).hexdigest(),blob.split(b"\n")
    return cache[key]


def collect(lean):
    cache={}
    for note,url,repo,rev,path,lo,hi in referenced():
        digest,lines=get(repo,rev,path,lean,cache)
        if not 1<=lo<=hi<=len(lines)-int(not lines[-1]):
            raise ValueError((url,len(lines)))
        section=b"\n".join(lines[lo-1:hi])
        assert section.strip()
        yield [note,url,digest,hashlib.sha256(section).hexdigest()]


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("lean",type=Path,help="pinned RH repository root")
    args=p.parse_args()
    current=list(collect(args.lean))
    with TABLE.open(encoding="utf-8",newline="") as stream:
        header,*expected=csv.reader(stream)
    assert current==expected
    urls={r[1] for r in current}
    with (HERE/"priority-sources.csv").open(encoding="utf-8",newline="") as stream:
        placements=list(csv.DictReader(stream))
    for r in placements:
        assert {r[key] for key in ("target_span","consumer_span","source_span","earlier_use")} <= urls
        assert r["source_date"]<"2026-11-20" and r["revision"] in r["source_span"]
    print("Verified",len(current),"note/span pairs in",len({r[1].split('#')[0] for r in current}),
          "files and",len(placements),"comparison records")
