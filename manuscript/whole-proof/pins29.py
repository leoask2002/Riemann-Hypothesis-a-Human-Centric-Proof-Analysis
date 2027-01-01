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
TABLES=['applications29']
pins.FILES=['historical29','plans29','visual29','selection29','paths29','arithmetic29']
pins.ALLOWED.add('AlexenderSokolov/cross-theory-formal-database')


pins.ALLOWED.update(["thirofoo/atcoder-archives","Hidestament/AtCoder","ktaroabobon/AtCoder","jump-dev/JuMP.jl","jump-dev/MultiObjectiveAlgorithms.jl","MaxL22/DecisionMethodsAndModels","openai/math","uzh-eth-mp/app","quevan/phlame","linjc16/Panacea"])


def get(repo,rev,path,original,cache):
    if repo=="leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis":
        assert rev=="3cfc4fe2cdfcd57048d5953e4d084f3c0e6be9ea" and ".." not in path.split("/")
        return (HERE.parents[1]/path).read_bytes()
    if repo=="lsernau/grh-lean":
        assert rev=="72fead102f663d5c7a407964a13dc0cf9d977207" and ".." not in path.split("/")
        return (SHORTER/path).read_bytes()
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
        assert mask==31,(c,mask)
        return c
    pairs={(owner(r["consumer"]),owner(r["target"])) for r in placements}
    assert pairs=={(968294,968290),(173384,173381)},pairs
    db.sql("create temp table placed(c int,p int)")
    db.executemany("insert into placed values (?,?)",sorted(pairs))
    assert set(db.sql("""select c,p from e join placed on e.src_id=c and e.dst_id=p
                         where via='value'""").fetchall())==pairs
    print("Two direct body references:",sorted(pairs))


def verify(*args):
    with (HERE/"receipts"/"pins29.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1]:r[2] for r in saved}
    entries=[]
    for table in TABLES:
        with (HERE/(table+"-uses.csv")).open(newline="") as f:
            entries.extend(csv.DictReader(f))
    assert [r["assessment"] for r in entries]==list("CCWUWWUWWCWWC")
    assert [r["id"] for r in entries]=="G25 G31 M13 M13 D51 D51 D51 D54 D54 D54 V15 V15 V15".split()
    with (HERE/"receipts"/"dates29.csv").open(newline="") as f:
        days={(r["repository"],r["version"]):r["created_at"][:10] for r in csv.DictReader(f)}
    assert len(days)==12
    for r in entries:
        assert all(r.values()) and r["independent"]=="unverified"
        for k in ["target","consumer","step","application"]:
            assert r[k] in urls
        repo,rev,path,*_=pins.PATTERN.fullmatch(r["step"]).groups()
        assert r["version"]==rev and r["date"]<"2026-11-20"
        assert pins.PATTERN.fullmatch(r["application"]).groups()[:2]==(repo,rev)
        if not repo.startswith("AlexenderSokolov/"):
            assert days[repo,rev]==r["date"]
            continue
        assert r["date"]<=days[repo,rev]<"2026-11-20"
        provenance=json.loads(get(repo,rev,path.rsplit("/",1)[0]+"/provenance.json",*args))
        assert r["date"]==provenance["retrieved_at"]
        assert r["theorem"].startswith(provenance["source_id"]+" ")
        assert path.endswith("source0.tex")
        assert provenance["primary"]["source_sha256"]==urls[r["step"]]
        assert provenance["author"].replace(",, ",", ")==r["authors"]
        if r['id']=='M13':
            target_repo,target_rev,*_=pins.PATTERN.fullmatch(r['target']).groups()
            assert target_repo=='openai/math'
            assert r['date']<days[target_repo,target_rev]
            assert pins.PATTERN.fullmatch(r['consumer']).groups()[:2]==(target_repo,target_rev)
    validate_edges(args[1].parent,[r for r in entries if r['id'].startswith("G")])
    # Check the original plotting commits against the later cited versions.
    for path,original,whole in [('etc/query_tool.py','bdff1780',True),
                                ('phlame/plot.py','b5456d4d',False)]:
        row=next(x for x in entries if path+'#' in x['step'])
        earlier=next(key for key in urls if '/blob/'+original in key)
        def blob(url):
            return get(*pins.PATTERN.fullmatch(url).groups()[:3],*args)
        a,b=blob(row['step']),blob(earlier)
        assert (a==b if whole else a.splitlines()[340:378]==b.splitlines()[350:388])
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len(set(urls.values())),"file hashes")
    print(len(entries),"historical comparisons")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    SHORTER=Path(sys.argv[3])
    verify(*map(Path,sys.argv[1:3]))
