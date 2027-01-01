"""Replay the historical spans, their chronology and the four-file owner and consumer graph."""
import csv
from collections import Counter
from pathlib import Path
from urllib.parse import unquote,quote
import re,sys,json
from pins49 import pins, anchors, receipt, HERE, ARCHIVE, get
from roles41 import read
from single32 import save

TABLES=('f50','k50','st50')
pins.FILES=list(TABLES)
pins.ALLOWED.update(['sagemath/sage','orzuk/Saranga','jwbober/conrey-dirichlet-characters',
                     'WangFrankie/QuadraticNumberFields','holdenlee/number-theory','omegaestable/math-docs'])
RELEASE='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/'


def lines(f):
    with (HERE/f).open(newline='') as h:
        reader=csv.DictReader(h)
        for i,row in enumerate(reader,2):
            assert reader.line_num==i
            yield f+'#L'+str(i),row


def sources():
    old={r['key']:r for r in receipt('alignment48')}
    checks={r['key']:r for f in TABLES for r in read(HERE/(f+'.csv'))}
    assert len(checks)==85
    assert set(checks)=={k for k,r in old.items() if r['body'] and
                          (r['blind44_overlap'] or r['prior_target_contains'])}
    refs=set()
    for k,r in checks.items():
        for u in (old[k]['prior_target_contains'],r['old_whole'],r['old_partial']):
            refs.update(u.split())
    data={}
    for f in sorted({a.split('#')[0] for a in refs}):
        data.update({s:r for s,r in lines(f) if s in refs})
    assert set(data)==refs and len(data)==74
    fresh={s:r for f in TABLES for s,r in lines(f+'-uses.csv')}
    assert not data.keys() & fresh.keys()
    assert len(fresh)==34
    return checks,data,fresh


def references():
    yield from pins.references()
    _,past,fresh=sources()
    values=[]
    for key,*links in anchors():
        values.extend(('priority26-'+key,u) for u in links)
    for ref,r in {**past,**fresh}.items():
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
    save(out,'pins50','article url file_sha256 span_sha256',saved)
    dig={r[1]:r[2] for r in saved}
    _,past,fresh=sources()
    available={(r['repository'],r['version']):r for n in range(25,50)
               if (HERE/'receipts'/f'dates{n}.csv').exists() for r in receipt('dates'+str(n))}
    meta={}
    used={}
    for ref,r in {**past,**fresh}.items():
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
        author=author.replace(chr(92)+chr(96)+'e','è')
        author=author.replace(chr(92)+chr(96)+'i','ì').replace('Pandey,,','Pandey,')
        assert author==r['authors'],(author,r['authors'])
        meta[url]=[url,j['source_id'][6:],r['date'],link+'#L1-L10',link+'#L10',dig[r['step']],pins.sha(m)]
    save(out,'dates50','repository version created_at url',[list(used[t].values()) for t in sorted(used)])
    save(out,'provenance50','source arxiv_version retrieved metadata date_span file_sha256 metadata_sha256',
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
    aligned={r['key']:r for r in receipt('alignment48')}
    labels=read(HERE/'blind48.csv')
    assert pins.sha((HERE/'blind48.csv').read_bytes())=='6bb6c1a09018a267182691c938ae594b4ee9d1990c118ca083928d6db6c3b4cc'
    assert len(labels)==len(aligned)==147
    ids=sorted({r['body'] for r in aligned.values() if r['body']})
    assert len(ids)==38
    raw=db.execute("""select id,name,file,start_line,end_line,thm_mask,aux_rule from k
                      where file in (?,?,?,?) order by id""",sorted({r['file'] for r in labels})).fetchall()
    def url(f,a,b):
        return RELEASE+quote(f,safe='/')+f'#L{a}-L{b}'
    members=[]
    for note in labels:
        key=note['key']
        old=aligned[key]
        f,a,b=note['file'],int(note['first']),int(note['last'])
        data='\n'.join((lean/f).read_text().splitlines()[a-1:b])
        assert pins.sha(data.encode())==old['sha256'] and old['url']==url(f,a,b)
        hits=[r for r in raw if r[2]==f and r[3]<=a<=b<=r[4]]
        owner=[str(r[0]) for r in hits if r[-1]=='self']
        assert owner==([old['body']] if old['body'] else [])
        if not owner:
            assert [i[0] for i in hits]==([143374,143375] if key=='S13' else [])
            if hits:
                assert all(t[1].startswith('Formalism.LFunctionChainParameters.LChain.XLarge._proof_')
                           and t[-2:]==(31,'prefix') for t in hits)
            members.append([key,note['declaration'],note['kind'],old['url'],
                            ' '.join(str(r[0]) for r in hits),old['sha256']])
    assert len(members)==37
    save(out,'unowned50','id declaration kind target generated sha256',members)
    users=[(int(t),int(c),int(m[c,int(t)])) for t in ids for c in m[:,int(t)].nonzero()[0]]
    client_ids=sorted({str(c) for _,c,_ in users})
    entries={c:(name,f,a,b,mask,aux) for c,name,f,a,b,mask,aux in
             db.execute('select id,name,file,start_line,end_line,thm_mask,aux_rule from k where id in ('+
                        ','.join(client_ids)+')').fetchall()}
    def link(c):
        _,f,a,b,mask,_=entries[c]
        assert mask and f and a and b
        return url(f,a,b)
    table=[]
    for t,c,mode in users:
        name,f,a,b,mask,aux=entries[c]
        assert mode in (1,2,3)
        if not mask:
            continue
        data='\n'.join((lean/f).read_text().splitlines()[a-1:b])
        assert data.strip()
        table.append([t,c,name,link(c),mask,aux,['','type','value','both'][mode],pins.sha(data.encode())])
    assert len(table)==197
    save(out,'consumers50','owner consumer_id name consumer mask association reference sha256',table)
    # Prefer a nearby substantive value use, keeping the complete list for alternatives.
    choice={142813:142825,142831:144635,203023:203033,203024:203028,203034:203071,
            1361221:1361228,1361224:1361227}
    for t in ids:
        u=int(t)
        for preferred in (142831,1361234):
            if m[preferred,u]&2:
                choice.setdefault(u,preferred)
        if u not in choice:
            candidates=[c for v,c,mode in users if u==v and mode&2 and entries[c][4:]==(31,'self')]
            if len(candidates)==1:
                choice[u]=candidates[0]
    routes=[]
    skip={r['id'] for r in receipt('routes49')}
    for key,r in aligned.items():
        if key in skip or not r['body']:
            continue
        t=int(r['body'])
        c=choice[t]
        assert entries[c][4:]==(31,'self') and m[c,t]&2
        routes.append([key,t,r['declaration'],r['url'],c,entries[c][0],link(c),
                       'both' if m[c,t]==3 else 'value'])
    assert len(routes)==85
    for d in fresh.values():
        key=d['id']
        if key=='K07':
            r=next(r for r in receipt('routes49') if r['id']==key)
            assert r['consumer']==d['consumer']
        else:
            assert next(z for z in routes if z[0]==key)[6]==d['consumer'],key
        assert aligned[key]['url']==d['target']
    save(out,'routes50','id owner name target consumer_id label consumer reference',routes)
    print('Owner to consumer pairs',Counter(row[6] for row in table))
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
