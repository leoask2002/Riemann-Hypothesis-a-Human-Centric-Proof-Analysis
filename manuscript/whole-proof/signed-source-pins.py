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
TABLES=['applications-twenty-three']
pins.FILES=TABLES+['arithmetic-twenty-three','field-twenty-three','geometry-twenty-three','protocol-twenty-three',
                   'signed-guide','signed-replay','signed-junctions']
pins.ALLOWED.add('AlexenderSokolov/cross-theory-formal-database')


pins.ALLOWED.add('AxiomMath/partial-regularity')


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


def workflow(original,cache):
    ref="64018f28ca9b707b2290d3c64ec3c7e4645bb611"
    def read(path):
        return get("AxiomMath/partial-regularity",ref,path,original,cache).decode().splitlines()
    assert read(".environment")==["lean-4.26.0"]
    task=read("problem.lean")
    code=read("solution.lean")
    assert len(code)==3527 and task[59].strip()=="sorry"
    assert code[3523:3526]==task[56:59]
    assert code[-1].strip()=="exact count_isBigO_target α hα"
    for a,b,i,j in [(33,36,5,8),(39,40,10,11),(45,46,14,15),(50,52,18,20)]:
        assert task[a-1:b]==code[i-1:j]
    assert "∑ k ∈ Finset.Icc" in code[3223] and "∏ p ∈ vonStaudtPrimes" in code[1889]
    print("Definitions, theorem text and proof split match the published files")


def validate_edges(folder,placements):
    from paths import connection
    db=connection(folder)
    def owner(url):
        repo,rev,path,lo,hi=pins.PATTERN.fullmatch(url).groups()
        assert repo=="leanprover-community/riemann-hypothesis"
        [(c,mask)]=db.execute("""select id,thm_mask from k where kind='theorem' and aux_rule='self'
                          and file=? and start_line<=? and end_line>=?""",[path,int(lo),int(hi or lo)]).fetchall()
        assert mask==31
        return c
    pairs={(owner(r["consumer"]),owner(r["target"])) for r in placements}
    assert len(pairs)==7
    db.sql("create temp table placed(c int,p int)")
    db.executemany("insert into placed values (?,?)",sorted(pairs))
    assert set(db.sql("""select c,p from e join placed on e.src_id=c and e.dst_id=p
                         where via='value'""").fetchall())==pairs
    print("Seven direct body references:",sorted(pairs))


def verify(*args):
    with (HERE/"receipts"/"signed-source-pins.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    for url,sha in [(r[1],r[2]) for r in saved if '/source0.tex#' in r[1]]:
        repo,rev,path,*_=pins.PATTERN.fullmatch(url).groups()
        meta=json.loads(get(repo,rev,path.replace("source0.tex","provenance.json"),*args))
        assert meta["primary"]["source_sha256"]==sha and meta["retrieved_at"]=="2026-10-05"
        assert meta["source_id"].split(":")[1] in ["2312.12890v3","2103.06864v4","2411.04897v2","2506.18909v1","2602.05090v1","2601.01727v1","2604.28015v2","2406.03050v3","2303.04373v2"]
    urls={r[1] for r in saved}
    placements=[]
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            placements.extend(csv.DictReader(f))
    assert [r["assessment"] for r in placements]==list("TCCUUCCC")
    assert [r["id"] for r in placements]==["G31","G08","G08","G13","G14","A08","R04","R05"]
    for r in placements:
        assert r["assessment"]=="U" or r["date"]<"2026-11-20"
        assert all(r.values()) and r["independent"]=="unverified"
        for k in ["target","consumer","application","step"]:
            assert r[k] in urls,(r["id"],k)
        assert r["version"]==r["application"].split("/blob/")[1].split("/")[0],r["id"]
    for r in placements:
        repo,rev,path,*_=pins.PATTERN.fullmatch(r["step"]).groups()
        provenance=json.loads(get(repo,rev,path.replace("source0.tex","provenance.json"),*args))
        assert r['theorem'].startswith(provenance["source_id"]+" ")
        assert r['date']==provenance["retrieved_at"]
        assert provenance["author"]==r["authors"]
        assert r["step"].split("#")[0]==r["application"].split("#")[0]
    workflow(*args)
    validate_edges(args[1].parent,placements)
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len({v[2] for v in saved}),"file hashes")
    print(len(placements),"comparisons including two exclusions")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:]))
