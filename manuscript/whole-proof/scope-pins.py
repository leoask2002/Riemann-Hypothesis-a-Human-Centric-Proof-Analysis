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
TABLES=['applications26','applications26-optional']
pins.FILES=['applications26','g08scope26','g31scope26','readers26','graph26','priority26','helpers26','analytic26','scope-guide','scope-replay']
pins.ALLOWED.add('AlexenderSokolov/cross-theory-formal-database')


pins.ALLOWED.update(['b-mehta/maths-notes','Name-Kompsky/tripos','igraph/igraph','eclipse-mat/mat',
                     'james-shore/rh-proof-dependencies','sagemath/sage','SunShijunOvO/Karatsuba-Basic-Analytic-Number-Theory'])


def get(repo,rev,path,original,cache):
    if repo=="leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis":
        assert rev=="b055c948a2782a962b64484c685a7bcfef78df7c" and ".." not in path.split("/")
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


def validate_edges(folder,placements):
    from paths import connection
    db=connection(folder)
    def owner(url):
        repo,rev,path,lo,hi=pins.PATTERN.fullmatch(url).groups()
        assert repo=="leanprover-community/riemann-hypothesis"
        [(c,mask)]=db.execute("""select id,thm_mask from k where kind='theorem' and aux_rule='self'
                          and file=? and start_line<=? and end_line>=?""",[path,int(lo),int(hi or lo)]).fetchall()
        assert mask==(8 if c in (1484718,1484719) else 31)
        return c
    pairs={(owner(r["consumer"]),owner(r["target"])) for r in placements}
    assert pairs=={(173384,173381),(1038818,1036725),(143001,143000),(145190,145188),
                   (145330,145329),(145291,145282),(1484719,1484718)}
    db.sql("create temp table placed(c int,p int)")
    db.executemany("insert into placed values (?,?)",sorted(pairs))
    assert set(db.sql("""select c,p from e join placed on e.src_id=c and e.dst_id=p
                         where via='value'""").fetchall())==pairs
    print("Seven direct body references:",sorted(pairs))


def verify(*args):
    with (HERE/"receipts"/"scope-pins.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1]:r[2] for r in saved}
    entries=[]
    for table in TABLES:
        with (HERE/(table+"-uses.csv")).open(newline="") as f:
            entries.extend(csv.DictReader(f))
    assert [r["assessment"] for r in entries]==list("CCCWWCCWWWCW")
    assert [r["id"] for r in entries]=="G31 G31 G08 A02 A05 A08 A11 D08 D13 D21 D52 A18".split()
    with (HERE/"receipts"/"scope-dates.csv").open(newline="") as f:
        days={(r["repository"],r["version"]):r["created_at"][:10] for r in csv.DictReader(f)}
    assert len(days)==8
    for r in entries:
        assert all(r.values()) and r["independent"]=="unverified"
        for k in ["target","consumer","step","application"]:
            assert r[k] in urls
        repo,rev,path,*_=pins.PATTERN.fullmatch(r["step"]).groups()
        assert r["version"]==rev and r["date"]<"2026-11-20"
        assert pins.PATTERN.fullmatch(r["application"]).groups()[:2]==(repo,rev)
        if not r["id"].startswith("G"):
            assert days[repo,rev]==r["date"]
            continue
        assert r["date"]<=days[repo,rev]<"2026-11-20"
        provenance=json.loads(get(repo,rev,path.rsplit("/",1)[0]+"/provenance.json",*args))
        assert r["date"]==provenance["retrieved_at"]
        if r["id"]=="G31":
            assert r["theorem"].startswith(provenance["source_id"]+" ")
            assert path.endswith("source0.tex")
            assert provenance["primary"]["source_sha256"]==urls[r["step"]]
            assert provenance["author"]==r["authors"]
        else:
            assert provenance["source_id"]=="doi:10.5802/jep.129"
            assert provenance["author"].replace(";",",")==r["authors"]
            part=b"\n".join(get(repo,rev,path,*args).split(b"\n")[130:2859])+b"\n"
            assert provenance["contexts"][0]["excerpt_sha256"]==pins.sha(part)
    validate_edges(args[1].parent,[r for r in entries if not r["id"].startswith("D")])
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len(set(urls.values())),"file hashes")
    print(len(entries),"comparisons including one optional")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:]))
