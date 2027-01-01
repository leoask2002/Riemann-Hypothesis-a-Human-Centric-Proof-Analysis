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
TABLES=['field35','chain35','arith35','analytic35']
pins.FILES=TABLES+['sources35']
ARCHIVE='AlexenderSokolov/cross-theory-formal-database'
pins.ALLOWED.update([ARCHIVE,'holdenlee/number-theory','jordanbell2357/jordanbell2357.github.io',
                     'orzuk/Saranga','omegaestable/math-docs','ramare-olivier/ramare-olivier.github.io',
                     'jump-dev/JuMP.jl'])
get=pins.get


def receipt(which):
    with (HERE/'receipts'/(which+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))


def references():
    yield from pins.references()
    for name,cols in [('provenance35',['metadata','date_span']),('snapshot35',['metadata'])]:
        for row in receipt(name):
            for key in cols:
                m=pins.PATTERN.fullmatch(row[key])
                repo,rev,path,lo,hi=m.groups()
                yield (name,m.group(),repo,rev,path,int(lo),int(hi or lo))
    for name in TABLES:
        with (HERE/(name+"-uses.csv")).open(newline="") as f:
            for row in csv.DictReader(f):
                for key in ("target","consumer","step","application"):
                    if name=='analytic35' and key in ('step','application'):
                        continue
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
    with (HERE/'receipts'/'pins35.csv').open(newline='') as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1]:r[2] for r in saved}
    entries=[]
    for table in TABLES:
        with (HERE/(table+'-uses.csv')).open(newline='') as f:
            entries.extend(csv.DictReader(f))
    with (HERE/'receipts'/'dates35.csv').open(newline='') as f:
        days={(r['repository'],r['version']):r['created_at'][:10] for r in csv.DictReader(f)}
    assert len(days)==6
    with (HERE/'receipts'/'checked33.csv').open(newline='') as f:
        graph={(r['body'],r['target'],r['application']) for r in csv.DictReader(f)}
    assert len(graph)==273
    assert [r['assessment'] for r in entries]==list('WCUTTTUWCCU'+'C'*8)
    with (HERE/'analytic35-pdfs.csv').open(newline='') as f:
        books=list(csv.DictReader(f))
    for book in books:
        match=pins.PATTERN.fullmatch(book['blob']+'#L1')
        assert match and pins.sha(get(*match.groups()[:3],*args))==book['sha256']
    [snap]=receipt('snapshot35')
    assert urls[snap['metadata']]==snap['metadata_sha256']
    assert snap['arxiv_revision']=='unspecified'
    arxiv={r['source']:r for r in receipt('provenance35')}
    assert len(arxiv)==4
    used=set()
    for r in entries:
        assert all(r.values()) and r["independent"]=="unverified"
        if r['id'].isdigit():
            assert (r['id'],r['target'],r['consumer']) in graph,r['id']
        if r['id'] in {'A03','A08','A19','A20','J04','J25','J-Aζ','J-log'}:
            assert r['target'] in urls and r['consumer'] in urls
            repo='ramare-olivier/ramare-olivier.github.io'
            assert r['date']==days[repo,r['version']]<'2026-11-20'
            continue
        for k in ["target","consumer","step","application"]:
            assert r[k] in urls
        repo,rev,path,*_=pins.PATTERN.fullmatch(r["step"]).groups()
        assert r["version"]==rev and r["date"]<=days[repo,rev]<"2026-11-20"
        assert pins.PATTERN.fullmatch(r["application"]).groups()[:2]==(repo,rev)
        if repo=='orzuk/Saranga':
            assert r['step'].split('#')[0]==snap['source'] and urls[r['step']]==snap['file_sha256']
            assert snap['snapshot_date']==r['date'] and snap['arxiv_id'] in r['step']
        if repo!=ARCHIVE:
            assert r["date"]==days[repo,rev],repo
            continue
        source=r['step'].split('#')[0]
        used.add(source)
        m=arxiv[source]
        assert m['retrieved']==r['date'] and m['file_sha256']==urls[r['step']]
        assert urls[m['metadata']]==m['metadata_sha256']==urls[m['date_span']]
        mp=pins.PATTERN.fullmatch(m['metadata']).groups()
        assert mp[:2]==(repo,rev)
        data=json.loads(get(repo,rev,mp[2],*args))
        assert data['source_url'].endswith('/'+m['arxiv_version']) and m['arxiv_version'] in r['theorem']
        assert data['retrieved_at'][:10]==m['retrieved']
        author=data['author']
        if m['arxiv_version']=='2608.14145v2':
            assert b'Hung T. Dang' in get(repo,rev,path,*args).split(b'\n')[78]
            author=author.split('; ')[-1]
        assert author.replace(',,',',').replace(' ','')==r['authors'].replace(' ','')
        if path.endswith('source0.tex'):
            assert data['primary']['source_sha256']==m['file_sha256']
        else:
            assert data['native_author_tex'] and data['tex_sha256'] is None
            assert path.endswith('/'+data['primary'][0]['path'])
    assert used==arxiv.keys()
    from paths import connection
    db=connection(args[1].parent)
    def owner(url):
        _,_,path,a,b=pins.PATTERN.fullmatch(url).groups()
        [pair]=db.execute("""select id,thm_mask from k where aux_rule='self'
                      and file=? and start_line<=? and end_line>=?""",[path,int(a),int(b or a)]).fetchall()
        return pair
    pairs=set()
    for r in entries:
        (i,x),(j,y)=owner(r['target']),owner(r['consumer'])
        assert x==y=={'A19':8,'A20':3,'J25':8}.get(r['id'],31)
        assert db.execute("select via from e where src_id=? and dst_id=? and via='value'",[j,i]).fetchall()==[('value',)]
        pairs.add((r['id'],i,j,y))
    assert len(pairs)==13
    print('direct edges with path masks',sorted(pairs))
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len(set(urls.values())),"file hashes")
    print(len(entries),"comparisons",len(set(r['id'] for r in entries)),"target labels")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:3]))
