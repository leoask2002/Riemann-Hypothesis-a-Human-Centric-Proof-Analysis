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
TABLES=['places33','character33']
pins.FILES=['maps33','clique33','character33','orbit33','rank33','places33']
pins.ALLOWED.update(['sagemath/sage','seewoo5/math-notes','jwbober/conrey-dirichlet-characters',
                     'isabelle-prover/mirror-afp-devel'])
get=pins.get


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
    with (HERE/'receipts'/'pins33.csv').open(newline='') as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1]:r[2] for r in saved}
    entries=[]
    for table in TABLES:
        with (HERE/(table+'-uses.csv')).open(newline='') as f:
            entries.extend(csv.DictReader(f))
    with (HERE/'receipts'/'dates33.csv').open(newline='') as f:
        days={(r['repository'],r['version']):r['created_at'][:10] for r in csv.DictReader(f)}
    assert len(days)==6
    with (HERE/'receipts'/'checked33.csv').open(newline='') as f:
        graph={(r['body'],r['target'],r['application']) for r in csv.DictReader(f)}
    assert len(graph)==273
    assert [r['assessment'] for r in entries]==list('WWWCWWWWCCCUCCWCCCCCC')
    assert len({r['application'] for r in entries})==21
    for r in entries:
        assert all(r.values()) and r["independent"]=="unverified"
        assert (r['id'],r['target'],r['consumer']) in graph,r['id']
        for k in ["target","consumer","step","application"]:
            assert r[k] in urls
        repo,rev,path,*_=pins.PATTERN.fullmatch(r["step"]).groups()
        assert r["version"]==rev and r["date"]==days[repo,rev]<"2026-11-20",(repo,rev,r["version"],r["date"],days[repo,rev])
        assert pins.PATTERN.fullmatch(r["application"]).groups()[:2]==(repo,rev)
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len(set(urls.values())),"file hashes")
    print(len(entries),"comparisons",len(set(r['id'] for r in entries)),"body targets")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:3]))
