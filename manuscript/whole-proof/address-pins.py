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
TABLES=['applications-twenty-two']
pins.FILES=TABLES+['arithmetic-twenty-two','field-twenty-two','geometry-twenty-two','trace-twenty-two',
                   'descent-twenty-two','address-guide','address-replay']
pins.ALLOWED.add('AlexenderSokolov/cross-theory-formal-database')


def get(repo,rev,path,original,cache):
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
    with (HERE/"receipts"/"address-pins.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    for url,sha in [(r[1],r[2]) for r in saved if '/source0.tex#' in r[1]]:
        repo,rev,path,*_=pins.PATTERN.fullmatch(url).groups()
        meta=json.loads(get(repo,rev,path.replace("source0.tex","provenance.json"),*args))
        assert meta["primary"]["source_sha256"]==sha and meta["retrieved_at"]=="2026-10-05"
        assert meta["source_id"].split(":")[1] in {"2608.15947v2","2509.14280v2","2602.21047v3","2604.26659v2","2605.03349v1"}
    urls={r[1] for r in saved}
    placements=[]
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            placements.extend(csv.DictReader(f))
    assert [r["assessment"] for r in placements]==list("CCUCCCU")
    assert [r["id"] for r in placements]==["G51","G04","G51","G13","G13","G17","G17"]
    for r in placements:
        assert r["assessment"]=="U" or r["date"]<"2026-11-20"
        assert all(r.values()) and r["independent"]=="unverified"
        for k in ["target","consumer","application","step"]:
            assert r[k] in urls,(r["id"],k)
        assert r["version"]==r["application"].split("/blob/")[1].split("/")[0],r["id"]
    sites=list(csv.DictReader((HERE/"receipts/address-sites.csv").read_text().splitlines()))
    def owner(url):
        _,_,path,start,end=pins.PATTERN.fullmatch(url).groups()
        [row]=[s for s in sites if s['file']==path and int(s['start'])<=int(start)
               and int(end or start)<=int(s['end'])]
        assert row['body_mask']=='31'
        return row['c']
    inputs = {(x['c'],x['p']) for x in csv.DictReader((HERE/"receipts/address-inputs.csv").read_text().splitlines())
              if x["d"]=="1"}
    edges=set()
    for r in placements:
        edge=(owner(r["consumer"]),owner(r["target"]))
        assert edge in inputs
        edges.add(edge)
        repo,rev,path,*_=pins.PATTERN.fullmatch(r["step"]).groups()
        provenance=json.loads(get(repo,rev,path.replace("source0.tex","provenance.json"),*args))
        assert r['theorem'].startswith(provenance["source_id"]+" ")
        assert r['date']==provenance["retrieved_at"]
    assert len(edges)==5
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len({v[2] for v in saved}),"file hashes")
    print(len(placements),"comparisons including two exclusions")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:]))
