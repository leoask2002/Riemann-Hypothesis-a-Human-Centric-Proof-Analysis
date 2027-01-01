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
TABLES=['first38','middle38','late38','second38','community38']
pins.FILES=TABLES+['extrema38','weights38','indexbound38','selmer38','meeting38','torsion38']
ARCHIVE='AlexenderSokolov/cross-theory-formal-database'
pins.ALLOWED.update([ARCHIVE,'oscar-system/Oscar.jl','sof-pan/sma_project','mariosdrth/comm'])


def get(repo,rev,path,lean,cache):
    if repo=='leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis':
        assert rev=='b06ff6a84ac0d7c5124739227238281e86ac42fe'
        assert path in ('analysis/clustering/communities/Community.cs','analysis/clustering/communities/report.py')
        return (HERE.parents[1]/path).read_bytes()
    return pins.get(repo,rev,path,lean,cache)


def receipt(which):
    with (HERE/'receipts'/(which+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))


def references():
    yield from pins.references()
    for name,cols in [('provenance38',['metadata','date_span'])]:
        for row in receipt(name):
            for key in cols:
                m=pins.PATTERN.fullmatch(row[key])
                repo,rev,path,lo,hi=m.groups()
                yield (name,m.group(),repo,rev,path,int(lo),int(hi or lo))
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
    with (HERE/'receipts'/'pins38.csv').open(newline='') as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1]:r[2] for r in saved}
    entries=[]
    for table in TABLES:
        with (HERE/(table+'-uses.csv')).open(newline='') as f:
            entries.extend(csv.DictReader(f))
    with (HERE/'receipts'/'dates38.csv').open(newline='') as f:
        days={(r['repository'],r['version']):r['created_at'][:10] for r in csv.DictReader(f)}
    assert len(days)==5 and all(day<'2026-11-20' for day in days.values())
    with (HERE/'receipts'/'checked33.csv').open(newline='') as f:
        graph={(r['body'],r['target'],r['application']) for r in csv.DictReader(f)}
    assert len(graph)==273
    assert [r['assessment'] for r in entries]==list('CCCWWWWCWCCU')
    extras={a['kernel']:a for a in receipt('owners37')}
    arxiv={r['source']:r for r in receipt('provenance38')}
    assert len(arxiv)==1
    used=set()
    for r in entries:
        assert all(r.values()) and r["independent"]=="unverified"
        if r['id'] in extras:
            a=extras[r['id']]
            assert a['target']==r['target'] and a['consumer']==r['consumer'],r['id']
        elif r['id'].isdigit():
            assert (r['id'],r['target'],r['consumer']) in graph,r['id']
        for k in ["target","consumer","step","application"]:
            assert r[k] in urls
        repo,rev,path,*_=pins.PATTERN.fullmatch(r["step"]).groups()
        assert r["version"]==rev and r["date"]<=days[repo,rev]<"2026-11-20"
        assert pins.PATTERN.fullmatch(r["application"]).groups()[:2]==(repo,rev)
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
        if r['id']=='D35':
            continue
        (i,x),(j,y)=owner(r['target']),owner(r['consumer'])
        assert x==y==31
        assert db.execute("select via from e where src_id=? and dst_id=? and via='value'",[j,i]).fetchall()==[('value',)]
        pairs.add((r['id'],i,j,y))
    assert len(pairs)==5
    assert all(int(k)==i for k,i,j,y in pairs)
    twin=[h for u,h in urls.items() if u.endswith('/leiden.py#L8-L40')]
    assert len(twin)==2 and twin[0]==twin[1]
    print('direct edges with path masks',sorted(pairs))
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len(set(urls.values())),"file hashes")
    print(len(entries),"comparisons",len(set(r['id'] for r in entries)),"target labels")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:3]))
