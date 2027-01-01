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
TABLES=['product47','theta47','whole47','history47']
pins.FILES=TABLES+['audit47','caller47','drops47']
ARCHIVE='AlexenderSokolov/cross-theory-formal-database'
pins.ALLOWED.update({ARCHIVE,'james-shore/rh-proof-dependencies','Multramate/multramate.github.io',
                     'ndthanh308/IntroDS_LAB','zhangshenxing/zhangshenxing.github.io'})
get=pins.get


def receipt(which):
    with (HERE/'receipts'/(which+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))


def references():
    yield from pins.references()
    with (HERE/'drops47.csv').open(newline='') as f:
        for row in csv.DictReader(f):
            for key in ('target','evidence'):
                url=row[key]
                repo,rev,path,lo,hi=pins.PATTERN.fullmatch(url).groups()
                yield ('drops47-csv',url,repo,rev,path,int(lo),int(hi or lo))
    for key,*links in anchors():
        for url in links:
            repo,rev,path,lo,hi=pins.PATTERN.fullmatch(url).groups()
            yield ('priority26-'+key,url,repo,rev,path,int(lo),int(hi or lo))
    for name,cols in [('provenance47',['metadata','date_span'])]:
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
    with (HERE/'receipts'/'pins47.csv').open(newline='') as f:
        header,*saved=csv.reader(f)
    assert saved==list(records(*args))
    urls={r[1]:r[2] for r in saved}
    entries=[]
    for table in TABLES:
        with (HERE/(table+'-uses.csv')).open(newline='') as f:
            entries.extend(csv.DictReader(f))
    with (HERE/'receipts'/'dates47.csv').open(newline='') as f:
        days={(r['repository'],r['version']):r['created_at'][:10] for r in csv.DictReader(f)}
    assert len(days)==4 and all(day<'2026-11-20' for day in days.values())
    from collections import Counter
    from connections import PRIORITY
    assert len(entries)==12 and Counter(r['assessment'] for r in entries)=={'W':1,'C':9,'U':2}
    assert set(r['id'] for r in entries)==set(PAIRS)
    arxiv={r['source']:r for r in receipt('provenance47')}
    assert len(arxiv)==8
    used=set()
    for r in entries:
        assert all(r.values()) and r["independent"]=="unverified"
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
        author=data['author'].replace(r"\'e",'é').replace(r"\'A",'Á').replace(r'\"u','ü')
        author=author.replace(chr(92)+chr(96)+'e','è')
        assert author.replace('$^{*}$','').replace(' ','')==r['authors'].replace(' ',''),author
        assert path.endswith('/source0.tex') and data['primary']['source_sha256']==m['file_sha256']
    assert len(used)==8
    for source,m in arxiv.items():
        actual=[url for url in urls if url.startswith(source+'#L')]
        assert actual and all(urls[url]==m['file_sha256'] for url in actual),source
        data=json.loads(get(*pins.PATTERN.fullmatch(m['metadata']).groups()[:3],*args))
        assert data['primary']['source_sha256']==m['file_sha256']
        assert data['source_id']=='arxiv:'+m['arxiv_version'] and data['retrieved_at'][:10]==m['retrieved']
        assert m['metadata_sha256']==urls[m['metadata']]==urls[m['date_span']]
    paths(entries,args[1].parent)
    print(len(saved),"note-range pairs,",len(urls),"source ranges,",len(set(urls.values())),"file hashes")
    print(len(entries),"comparisons",len(set(r['id'] for r in entries)),"target labels")


def anchors():
    import re
    from connections import PRIORITY
    lines=(HERE/'priority26.md').read_text().splitlines()
    for code in sorted(PRIORITY):
        row=next(t for t in lines if t.startswith('| '+code+' |'))
        left,right,meet=re.findall(r'https:[^)]+',row)
        yield code,left,right,meet


# Target owner, consumer, path mask and bounds of the cited portions.
# In particular, the same line range also contains a generated declaration at G31.
PAIRS={
    'G13':(1361234,1363699,31,110,172,49,54),
    'A06':(145266,145330,31,248,258,13,17),
    '1361233':(1361233,1361234,31,54,68,110,172),
    'G31':(142798,142831,31,17,19,97,114),
    'J20':(203032,245508,31,132,155,12,15),
    'G08':(1038944,1038945,31,13,16,18,19),
    'A19':(1484717,1484718,8,35,40,42,57),
    'A20':(55490,1484703,3,29,32,9,9)
}


def paths(entries,work):
    import connections as k
    from urllib.parse import unquote
    db=k.connection(work)
    m=k.references(db)
    rev=k.flipped(m,True)
    saved={r['id']:r for r in receipt('connections') if r['test']=='value'}
    places={r['id']:r for r in receipt('scope-placements')}
    for r in entries:
        t,c,mask,a,b,i,j=PAIRS[r['id']]
        for node,key,lo,hi in [(t,'target',a,b),(c,'consumer',i,j)]:
            repo,_,src,left,right=pins.PATTERN.fullmatch(r[key]).groups()
            assert repo=='leanprover-community/riemann-hypothesis'
            assert (int(left),int(right or left))==(lo,hi)
            fname,x,y,paths=db.execute(
                "select file,start_line,end_line,thm_mask from k where id=?",[node]).fetchone()
            assert (fname,paths)==(unquote(src),mask) and x<=lo<=hi<=y
        if r['id']!='J20':
            assert m[c,t]&2
    def check(u,url):
        _,_,path,a,b=pins.PATTERN.fullmatch(url).groups()
        file,lo,hi,mask=db.execute(
            "select file,start_line,end_line,thm_mask from k where id=?",[u]).fetchone()
        assert (file,lo,hi,mask)==(unquote(path),int(a),int(b or a),31),(u,lo,hi,url)
    for code,left,right,meet in anchors():
        row=saved[code]
        a,b,c=[int(row[x]) for x in ['left_kernel','right_kernel','meeting']]
        assert [a,b,c]==[int(places[code][x]) for x in ['left_id','right_id','meeting']]
        check(a,left)
        check(b,right)
        check(c,meet)
        rel,x,y,best=k.relation(a,b,{u:k.users(rev,u) for u in (a,b)})
        assert rel==row['relation'] and best==[c] and x[-1]==y[-1]==c
        assert (len(x)-1,len(y)-1)==(int(row['left_hops']),int(row['right_hops']))
        consumer=c
        if code=='J18':
            consumer=968294
            assert m[consumer,c]&2
        for r in entries:
            if r['id']==code:
                assert r['target']==left
                check(consumer,r['consumer'])
        print(code,rel,len(x)-1,len(y)-1,c,'consumer',consumer)


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:3]))
