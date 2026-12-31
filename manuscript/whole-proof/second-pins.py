"""Check every cited immutable GitHub line range in the second-use and five-step notes."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
from urllib.parse import quote,unquote
from urllib.request import urlopen

HERE=Path(__file__).resolve().parent
FILES="five-a five-b further-singles g18-r01 nine oscar r02-r03 residual unitary".split()
PATTERN=re.compile(r"https://github.com/([-\w.]+/[-\w.]+)/blob/([0-9a-f]{40})/([^#)\s]+)#L(\d+)(?:-L(\d+))?")
TABLE=HERE/"receipts"/"second-pins.csv"
ALLOWED={"leanprover-community/mathlib3","leanprover-community/mathlib4","stacks/stacks-project",
         "thofma/Hecke.jl","oscar-system/Oscar.jl","kedlaya/cft","Femme-Etale/Notes",
         "math-comp/math-comp","math-comp/odd-order"}


def references():
    for name in FILES:
        content=(HERE/(name+".md")).read_text()
        matches=set(PATTERN.finditer(content))
        assert len(matches)==sum("#L" in u for u in re.findall(r"https://github.com/[^\s)]+",content)),name
        for m in matches:
            repo,rev,path,lo,hi=m.groups()
            yield (name,m.group(),repo,rev,path,int(lo),int(hi or lo))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def get(repo,rev,path,lean,cache):
    if repo=="leanprover-community/riemann-hypothesis":
        assert rev=="40e56bab026552e089d7afcfeff08d2defb9c005" and (path.startswith("src/") or path=="lake-manifest.json")
        return (lean/unquote(path)).read_bytes()
    if repo=="leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis":
        assert rev=="73225c907db74ff63bd1974f9cbbe59dae559b1c"
        return (HERE.parents[1]/path).read_bytes()
    assert repo in ALLOWED and ".." not in path.split("/")
    url=f"https://raw.githubusercontent.com/{repo}/{rev}/"+quote(unquote(path),safe="/")
    target=cache/sha(url.encode())
    if not target.exists():
        with urlopen(url,timeout=45) as response:
            blob=response.read()
        target.write_bytes(blob)
    return target.read_bytes()


def collect(lean,cache):
    cache.mkdir(parents=True,exist_ok=True)
    blobs={}
    for note,url,repo,rev,path,lo,hi in sorted(set(references())):
        key=(repo,rev,path)
        if key not in blobs:
            data=get(*key,lean,cache)
            blobs[key]=sha(data),data.split(b"\n")
        digest,lines=blobs[key]
        assert 1<=lo<=hi<=len(lines)-int(not lines[-1]),(url,len(lines))
        portion=b"\n".join(lines[lo-1:hi])
        assert portion.strip()
        yield [note,url,digest,sha(portion)]


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("lean",type=Path,help="pinned RH repository root")
    p.add_argument("cache",type=Path,help="raw data cache, use an empty directory to fetch anew")
    a=p.parse_args()
    with TABLE.open(newline="") as f:
        header,*rows=csv.reader(f)
    actual=list(collect(a.lean,a.cache))
    assert rows==actual
    print(len(rows),"note and range pairs,",len({r[1] for r in rows}),"URLs,",len({r[2] for r in rows}),"file digests")
