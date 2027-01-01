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
TABLES=['local34','scales34','costs34','g31lit34']
pins.FILES=['costs34','joint34','local34','scales34','moments34','relay34']
ARCHIVE='AlexenderSokolov/cross-theory-formal-database'
pins.ALLOWED.update([ARCHIVE,'Name-Kompsky/tripos','b-mehta/maths-notes',
                     'vEnhance/napkin','yqiang7/gt-math6122-notes','planetmath/11_Number_theory'])
get=pins.get


def receipt(which):
    with (HERE/'receipts'/(which+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))


def references():
    yield from pins.references()
    for name,cols in [('provenance34',['metadata','date_span']),('reassigned34',['target','consumer','step','application'])]:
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
    with (HERE/'receipts'/'pins34.csv').open(newline='') as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1]:r[2] for r in saved}
    entries=[]
    for table in TABLES:
        with (HERE/(table+'-uses.csv')).open(newline='') as f:
            entries.extend(csv.DictReader(f))
    with (HERE/'receipts'/'dates34.csv').open(newline='') as f:
        days={(r['repository'],r['version']):r['created_at'][:10] for r in csv.DictReader(f)}
    assert len(days)==7
    with (HERE/'receipts'/'checked33.csv').open(newline='') as f:
        graph={(r['body'],r['target'],r['application']) for r in csv.DictReader(f)}
    assert len(graph)==273
    assert [r['assessment'] for r in entries]==list('WCCCCCCCCCUCCUCCCWWCCCCCCCCCCCWWWWWUWCUWCTUUU')
    assert len({r['application'] for r in entries})==43
    arxiv={r['source']:r for r in receipt('provenance34')}
    assert len(arxiv)==6
    used=set()
    for r in entries:
        assert all(r.values()) and r["independent"]=="unverified"
        if r['id'].isdigit():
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
        assert data['author'].replace(',,',',').replace(' ','')==r['authors'].replace(' ','')
        if path.endswith('source0.tex'):
            assert data['primary']['source_sha256']==m['file_sha256']
        else:
            assert data['native_author_tex'] and data['tex_sha256'] is None
            assert path.endswith('/'+data['primary'][0]['path'])
    assert used==arxiv.keys()
    with (HERE/'applications32-uses.csv').open(newline='') as f:
        earlier=[r for r in csv.DictReader(f) if r['id']=='G31']
    corrected=receipt('reassigned34')
    assert corrected==[dict(r,id='J20',target=r['target'].replace('507-L542','507-L592')) for r in earlier[1:]]
    for a,b in zip(entries[-5:-3],entries[-3:-1]):
        assert a['target']==corrected[0]['target'] and a['consumer']==corrected[0]['consumer']
        assert b['target']==earlier[0]['target'] and b['consumer']==earlier[0]['consumer']
        assert a['step']==b['step'] and a['application']==b['application']
    assert entries[-1]['target']==earlier[0]['target'] and entries[-1]['consumer']==earlier[0]['consumer']
    from paths import connection
    db=connection(args[1].parent)
    def owner(url):
        _,_,path,a,b=pins.PATTERN.fullmatch(url).groups()
        [(i,mask)]=db.execute("""select id,thm_mask from k where aux_rule='self'
                      and file=? and start_line<=? and end_line>=?""",[path,int(a),int(b)]).fetchall()
        assert mask==31
        return i
    for r in entries[-5:-1:2]:
        i,j=owner(r['target']),owner(r['consumer'])
        assert db.execute("select via from e where src_id=? and dst_id=? and via='value'",[j,i]).fetchall()==[('value',)]
        print(r['id'],i,'used in',j)
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len(set(urls.values())),"file hashes")
    print(len(entries),"comparisons",len(set(r['id'] for r in entries)),"target labels")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:3]))
