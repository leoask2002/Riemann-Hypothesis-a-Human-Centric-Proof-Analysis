"""Replay the historical spans, their chronology and the four-file owner and consumer graph."""
import csv
from collections import Counter
from pathlib import Path
from urllib.parse import unquote,quote
import re,sys,json
from pins49 import pins, anchors, receipt, HERE, ARCHIVE, get
from roles41 import read
from single32 import save

TABLES=['twist51','squeeze51','tensor51','last51','witt51','pole51']
pins.FILES=['heights51a','heights51b','heights51c','pole51','last51','witt51','id51','sets51']
RELEASE='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/'


def lines(f):
    with (HERE/f).open(newline='') as h:
        reader=csv.DictReader(h)
        for i,row in enumerate(reader,2):
            assert reader.line_num==i
            yield f+'#L'+str(i),row


def sources():
    rows={s:r for f in TABLES for s,r in lines(f+'-uses.csv')}
    assert len(rows)==21 and Counter(d['assessment'] for d in rows.values())=={'W':12,'C':9}
    return rows


def references():
    yield from pins.references()
    fresh=sources()
    values=[]
    for key,*links in anchors():
        values.extend(('priority26-'+key,u) for u in links)
    for ref,r in fresh.items():
        for k in ['target','consumer','step','application']:
            values.append((ref.split('.')[0],r[k]))
        if '/sources/' in r['step']:
            meta=r['step'].split('source0.tex')[0]+'provenance.json'
            values.extend(('article metadata',meta+a) for a in ('#L1-L10','#L10'))
    for name,url in values:
        match=pins.PATTERN.fullmatch(url)
        assert match,url
        repo,rev,path,a,b=match.groups()
        yield name,url,repo,rev,path,int(a),int(b or a)


def records(original,cache):
    cache.mkdir(exist_ok=True,parents=True)
    seen={}
    for note,url,repo,rev,path,lo,hi in sorted(set(references())):
        key=(repo,rev,path)
        if key not in seen:
            if repo=='leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis':
                assert path=='data/historical-evidence.csv' and rev=='f4e4b8c4e46dea22ffbf537ac2527086d1cc5613'
                data=(HERE.parents[1]/path).read_bytes()
            else:
                data=get(repo,rev,path,original,cache)
            seen[key]=(pins.sha(data),data.split(b"\n"))
        digest,lines=seen[key]
        assert 1<=lo<=hi<=len(lines)-int(not lines[-1]),url
        part=b"\n".join(lines[lo-1:hi])
        assert part.strip()
        yield [note,url,digest,pins.sha(part)]


def verify(lean,cache,out):
    out.mkdir(exist_ok=True,parents=True)
    saved=list(records(lean,cache))
    save(out,'pins51','article url file_sha256 span_sha256',saved)
    dig={r[1]:r[2] for r in saved}
    fresh=sources()
    available={(r['repository'],r['version']):r for n in range(25,51)
               if (HERE/'receipts'/f'dates{n}.csv').exists() for r in receipt('dates'+str(n))}
    meta={}
    used={}
    for ref,r in fresh.items():
        assert all(r.values()) and r['independent']=='unverified'
        repo,rev,path,*_=pins.PATTERN.fullmatch(r['step']).groups()
        assert pins.PATTERN.fullmatch(r['application']).groups()[:2]==(repo,rev)
        assert rev==r['version']
        item=available[repo,rev]
        used[repo,rev]=item
        day=item['created_at'][:10]
        assert r['date']<=day<'2026-11-20'
        if '/sources/' not in path:
            assert day==r['date']
            continue
        assert repo==ARCHIVE and path.endswith('/source0.tex')
        url=r['step'].split('#')[0]
        link=url.replace('source0.tex','provenance.json')
        m=get(repo,rev,path.replace('source0.tex','provenance.json'),lean,cache)
        j=json.loads(m)
        assert j['source_id'][6:] in r['theorem'] and j['source_url'].endswith('/'+j['source_id'][6:])
        assert j['retrieved_at'][:10]==r['date']
        assert dig[r['step']]==dig[r['application']]==j['primary']['source_sha256']
        assert pins.sha(m)==dig[link+'#L1-L10']==dig[link+'#L10']
        author=j['author'].replace(r"\'e",'é').replace(r'\"u','ü')
        author=author.replace(r"\'A",'Á').replace(r'\"a','ä')
        author=author.replace(chr(92)+chr(96)+'i','ì').replace('Pandey,,','Pandey,')
        assert author==r['authors'],(author,r['authors'])
        meta[url]=[url,j['source_id'][6:],r['date'],link+'#L1-L10',link+'#L10',dig[r['step']],pins.sha(m)]
    save(out,'dates51','repository version created_at url',[list(used[t].values()) for t in sorted(used)])
    save(out,'provenance51','source arxiv_version retrieved metadata date_span file_sha256 metadata_sha256',
         [meta[u] for u in sorted(meta)])
    print('Pins, spans, files, versions, articles',len(saved),len(dig),len(set(dig.values())),len(used),len(meta))
    paths(fresh,cache.parent,out,lean)


def paths(fresh,work,out,lean):
    import connections as k
    db=k.connection(work)
    m=k.references(db)
    rev=k.flipped(m,True)
    saved={r['id']:r for r in receipt('connections') if r['test']=='value'}
    places={r['id']:r for r in receipt('scope-placements')}
    from urllib.parse import quote
    locations={'K14':(203028,203034),'K30':(203033,203034),
               '1155957':(1155957,1156109),'1156196':(1156196,1156233),
               '1188125':(1188125,1188126),'1205400':(1205400,1205401),
               '1364559':(1364559,1364560),'A12':(145309,145326),'A13':(145323,145326)}
    assert set(locations)=={r['id'] for r in fresh.values()}
    def inspect(idx,url):
        _,_,path,a,b=pins.PATTERN.fullmatch(url).groups()
        name,f,lo,hi,mask,aux=db.execute("select name,file,start_line,end_line,thm_mask,aux_rule from k where id=?",[idx]).fetchone()
        assert f==unquote(path) and lo<=int(a)<=int(b or a)<=hi and mask==31 and aux=='self',(idx,f,lo,hi,a,b)
        return name
    rows=[]
    for key,(t,c) in locations.items():
        tests=[r for r in fresh.values() if r['id']==key]
        targets={(r['target'],r['consumer']) for r in tests}
        assert len(targets)==1
        target,client=targets.pop()
        assert m[c,t]&2,(key,t,c)
        rows.append([key,t,inspect(t,target),target,c,inspect(c,client),client,'both' if m[c,t]==3 else 'value'])
    save(out,'routes51','key owner name target client consumer_name consumer reference',rows)
    print('Nine local owner-consumer checks passed')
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
        print(code,rel,len(x)-1,len(y)-1,c,'consumer',consumer)


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    verify(*map(Path,sys.argv[1:4]))
