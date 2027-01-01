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
TABLES=['applications31']
pins.FILES=['tower31','arith31','probes31','frame31','second31']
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


def validate_edges(folder,placements):
    from paths import connection
    db=connection(folder)
    def owner(url):
        repo,rev,path,lo,hi=pins.PATTERN.fullmatch(url).groups()
        assert repo=="leanprover-community/riemann-hypothesis"
        [(c,mask)]=db.execute("""select id,thm_mask from k where kind in ('theorem','def') and aux_rule='self'
                          and file=? and start_line<=? and end_line>=?""",[path,int(lo),int(hi or lo)]).fetchall()
        assert mask==31,(c,mask)
        return c
    pairs={(owner(r["consumer"]),owner(r["target"])) for r in placements}
    assert pairs=={(1288099,1287539),(812236,812229),(245421,240310),(173381,173380)},pairs
    db.sql("create temp table placed(c int,p int)")
    db.executemany("insert into placed values (?,?)",sorted(pairs))
    assert set(db.sql("""select c,p from e join placed on e.src_id=c and e.dst_id=p
                         where via='value'""").fetchall())==pairs
    assert db.sql("""select c,p from e join placed on e.src_id=c and e.dst_id=p
                     where via='type'""").fetchall()==[(1288099,1287539)]
    print("Direct body references",sorted(pairs))


def verify(*args):
    with (HERE/"receipts"/"pins31.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1]:r[2] for r in saved}
    entries=[]
    for table in TABLES:
        with (HERE/(table+"-uses.csv")).open(newline="") as f:
            entries.extend(csv.DictReader(f))
    assert [r["assessment"] for r in entries]==list("CCCCC")
    assert [r["id"] for r in entries]=="G09 G08 G08 G17 G31".split()
    with (HERE/"receipts"/"dates31.csv").open(newline="") as f:
        days={(r["repository"],r["version"]):r["created_at"][:10] for r in csv.DictReader(f)}
    assert len(days)==1
    for r in entries:
        assert all(r.values()) and r["independent"]=="unverified"
        for k in ["target","consumer","step","application"]:
            assert r[k] in urls
        repo,rev,path,*_=pins.PATTERN.fullmatch(r["step"]).groups()
        assert r["version"]==rev and r["date"]<"2026-11-20"
        assert pins.PATTERN.fullmatch(r["application"]).groups()[:2]==(repo,rev)
        assert r["date"]<=days[repo,rev]<"2026-11-20"
        provenance=json.loads(get(repo,rev,path.rsplit("/",1)[0]+"/provenance.json",*args))
        assert r["date"]==provenance["retrieved_at"]
        assert r["theorem"].startswith(provenance["source_id"]+" ")
        assert path.endswith("source0.tex")
        assert provenance["primary"]["source_sha256"]==urls[r["step"]]
        assert provenance["author"].replace(",, ",", ")==r["authors"]
    validate_edges(args[1].parent,entries)
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len(set(urls.values())),"file hashes")
    print(len(entries),"historical comparisons")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    SHORTER=Path(sys.argv[3])
    verify(*map(Path,sys.argv[1:3]))
