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
TABLES=['applications28']
pins.FILES=['primary28','methods28','subset28','nested28','plus28']
pins.ALLOWED.add('AlexenderSokolov/cross-theory-formal-database')


pins.ALLOWED.update(['wfgu-git/Solve','wuyuhang05/My-OI-Code','yidouzhenzai/thesis2025_izu','mjc239/cairn'])


def get(repo,rev,path,original,cache):
    if repo=="leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis":
        assert rev=="4e817fbf710fd391786c1afa35ed04672b6b9025" and ".." not in path.split("/")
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
    assert pairs=={(1038823,1038818),(1363699,1361234),(1359915,1359914),
                   (1359579,1359578),(143689,143688)},pairs
    db.sql("create temp table placed(c int,p int)")
    db.executemany("insert into placed values (?,?)",sorted(pairs))
    assert set(db.sql("""select c,p from e join placed on e.src_id=c and e.dst_id=p
                         where via='value'""").fetchall())==pairs
    print("Five direct body references:",sorted(pairs))


def verify(*args):
    with (HERE/"receipts"/"pins28.csv").open(newline="") as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1]:r[2] for r in saved}
    entries=[]
    for table in TABLES:
        with (HERE/(table+"-uses.csv")).open(newline="") as f:
            entries.extend(csv.DictReader(f))
    assert [r["assessment"] for r in entries]==list("CCCCCCUWWWUU")
    assert [r["id"] for r in entries]=="G08 G08 G08 G13 G14 J14 G31 D41 D41 D52 D52 D52".split()
    with (HERE/"receipts"/"dates28.csv").open(newline="") as f:
        days={(r["repository"],r["version"]):r["created_at"][:10] for r in csv.DictReader(f)}
    assert len(days)==5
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
        if provenance["problem_id"]=="207923":
            assert provenance['author'].endswith('Anup B Dixit')
            assert r['authors']=='Anup B. Dixit' and r['assessment']=='U'
            assert b'Dixit' in b' '.join(get(repo,rev,path,*args).splitlines()[32:36])
        else:
            assert provenance["author"]==r["authors"]
    validate_edges(args[1].parent,[r for r in entries if not r["id"].startswith("D")])
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len(set(urls.values())),"file hashes")
    print(len(entries),"historical comparisons")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    SHORTER=Path(sys.argv[3])
    verify(*map(Path,sys.argv[1:3]))
