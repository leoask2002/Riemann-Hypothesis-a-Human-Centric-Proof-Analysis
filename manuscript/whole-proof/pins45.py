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
TABLES=['thin45','balance45','frob45','packets45']
pins.FILES=TABLES+['loc45']
ARCHIVE='AlexenderSokolov/cross-theory-formal-database'
pins.ALLOWED.update([ARCHIVE,'vEnhance/napkin','alexey-beshenov/bilu-p-adic'])
get=pins.get


def receipt(which):
    with (HERE/'receipts'/(which+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))


def references():
    yield from pins.references()
    for name,cols in [('provenance45',['metadata','date_span'])]:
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
    with (HERE/'receipts'/'pins45.csv').open(newline='') as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1]:r[2] for r in saved}
    entries=[]
    for table in TABLES:
        with (HERE/(table+'-uses.csv')).open(newline='') as f:
            entries.extend(csv.DictReader(f))
    with (HERE/'receipts'/'dates45.csv').open(newline='') as f:
        days={(r['repository'],r['version']):r['created_at'][:10] for r in csv.DictReader(f)}
    assert len(days)==5 and all(day<'2026-11-20' for day in days.values())
    from collections import Counter
    assert len(entries)==34 and Counter(r['assessment'] for r in entries)=={'C':18,'U':7,'W':9}
    extras={a['id']:a for a in receipt('blind-gaps44') if a['scope']!='off path'}
    assert len(extras)==21 and set(extras)=={r['id'] for r in entries}
    arxiv={r['source']:r for r in receipt('provenance45')}
    assert len(arxiv)==7
    used=set()
    for r in entries:
        assert all(r.values()) and r["independent"]=="unverified"
        if r['id']=='B44-085':
            assert extras[r['id']]['target']==r['target']
            assert r['consumer']==r['target'].rsplit('/',1)[0]+'/ShapeOf.lean#L24-L25'
        else:
            a=extras[r['id']]
            assert a['target']==r['target'] and a['consumer']==r['consumer'],r['id']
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
        author=data['author'].replace(r"\'e",'é').replace(r"\'A",'Á')
        assert author.replace('$^{*}$','').replace(' ','')==r['authors'].replace(' ',''),author
        assert path.endswith('/source0.tex') and data['primary']['source_sha256']==m['file_sha256']
    assert len(used)==7
    for source,m in arxiv.items():
        actual=[url for url in urls if url.startswith(source+'#L')]
        assert actual and all(urls[url]==m['file_sha256'] for url in actual),source
        data=json.loads(get(*pins.PATTERN.fullmatch(m['metadata']).groups()[:3],*args))
        assert data['primary']['source_sha256']==m['file_sha256']
        assert data['source_id']=='arxiv:'+m['arxiv_version'] and data['retrieved_at'][:10]==m['retrieved']
        assert m['metadata_sha256']==urls[m['metadata']]==urls[m['date_span']]
    from paths import connection
    db=connection(args[1].parent)
    old={r['id']:r['candidates'] for r in receipt('blind-paths44')}
    db.execute('create temp table span(code varchar,side varchar,file varchar,lo int,hi int)')
    sites=[]
    for code in sorted(extras):
        r=next(y for y in entries if y['id']==code)
        for side in ['target','consumer']:
            _,_,path,a,b=pins.PATTERN.fullmatch(r[side]).groups()
            sites.append([code,side,path,int(a),int(b or a)])
    db.executemany('insert into span values (?,?,?,?,?)',sites)
    db.execute("""create temp table located as
        select s.code,s.side,k.id,k.thm_mask from span s join k on s.file=k.file
        where k.aux_rule='self' and k.start_line<=s.hi and k.end_line>=s.lo""")
    pairs=db.execute("""select c.code,c.id,t.id,c.thm_mask,t.thm_mask,
              sum(case e.via when 'value' then 2 when 'type' then 1 else 16 end)
        from located c join located t on t.code=c.code
        join e on e.src_id=c.id and e.dst_id=t.id
        where c.side='consumer' and t.side='target' and c.id<>t.id
        group by all order by 1,2,3""").fetchall()
    for code in extras:
        found={f'{c}/{t}/{z}' for key,c,t,mc,mt,z in pairs if key==code}
        assert found==(set(old[code].split()) if code!='B44-085' else {'145496/137548/3'}),(code,found)
    assert all(a==b==31 and z in (2,3) for _,_,_,a,b,z in pairs)
    assert db.execute("""select src_id,via from e where src_id in (145496,237846)
        and dst_id=145416""").fetchall()==[(145496,'value')]
    print(len(pairs),'candidate edges across 21 corrected spans with mask 31, projection checked separately')
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len(set(urls.values())),"file hashes")
    print(len(entries),"comparisons",len(set(r['id'] for r in entries)),"target labels")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:3]))
