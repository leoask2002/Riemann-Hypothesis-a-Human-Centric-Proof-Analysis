"""Expand every direct site to type and value and distinguish auxiliary components from their users."""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from urllib.parse import quote
import csv,re,sys
import consumers33 as old
from consumers33 import R,BASE,read,write,spans,check,connection

SUPPLIERS={1275422:'torsion-free over Q',1275688:'torsion-free over a field',
           1334170:'nonzero level',1359148:'subtype prime'}


def run(work,lean,out):
    old.run(work,lean,out)
    for key in ['index33','checked33','reach33']:
        assert (out/(key+'.csv')).read_bytes()==(R/(key+'.csv')).read_bytes()
    db=connection(work)
    bodies={int(r['body']):r for r in read('body32')}
    groups={int(r['body']):r['scope'] for r in read('second33')}
    check(R/'uses34.csv','1f00416b9d0ea2eee47318069bdb525d35c0777bb647d9d838b39912fbfc5204')
    notes={}
    for k in ['uses33','more33','uses34']:
        for row in read(k):
            pair=(int(row['body']),int(row['consumer']))
            assert pair not in notes
            notes[pair]=(k,row['placement'])
    with (out/'direct33.csv').open(newline='') as f:
        earlier={(int(r['body']),int(r['consumer'])):r for r in csv.DictReader(f)}
    entries=db.sql('select dst_id,src_id,via from e where dst_id in '+str(tuple(bodies))).fetchall()
    assert len(entries)==len(set(entries))==2086
    v={(i,j) for i,j,w in entries if w=='value'}
    t={(i,j) for i,j,w in entries if w=='type'}
    assert v==earlier.keys() and len(t)==664 and len(t-v)==23
    assert set(notes)<=v and len(notes)==417
    assert all(i in SUPPLIERS for i,j in (v|t)-notes.keys())
    def get(ids):
        return {n:r for n,*r in db.sql('select id,name,decl,kind,aux_rule,shared_aux,file,start_line,end_line,thm_mask from k where id in '+str(tuple(ids))).fetchall()}
    meta=get({j for i,j in v|t})
    aux={j for j,row in meta.items() if row[3]!='self'}
    # Keep users separately. A declaration prefix alone cannot identify who consumes a proof.
    upstream=db.sql('select dst_id,src_id,via from e where dst_id in '+str(tuple(aux))+' order by all').fetchall()
    others=get({j for i,j,w in upstream})
    meta.update(others)
    names={r[1] for r in meta.values()}
    owners={d:(i,p,a,b) for d,i,p,a,b in db.execute('select name,id,file,start_line,end_line from k where name in (select unnest(?))',[sorted(names)]).fetchall()}
    assert len(owners)==len(names)

    @lru_cache(None)
    def lines(p):
        return (lean/p).read_bytes().split(b'\n')
    def site(j):
        n,d,k,r,s,p,a,b,m=meta[j]
        assert m==31 and 1<=a<=b<=len(lines(p))-int(not lines(p)[-1])
        u,q,x,y=owners[d]
        assert (p,a,b)==(q,x,y)
        url=BASE+quote(p,safe='/')+f'#L{a}-L{b}'
        return u,url,sha256(b'\n'.join(lines(p)[a-1:b])).hexdigest()
    paths=[]
    for i,j,w in upstream:
        u,url,digest=site(j)
        paths.append([i,j,w,meta[i][3],int(meta[i][4]),site(i)[0],u,int(u!=site(i)[0]),url,digest])
    assert len(paths)==699 and len(aux)==149
    print('Auxiliaries and immediate references',len(aux),len(paths),len({r[1] for r in paths}),
          Counter((r[3],r[2],r[7]) for r in paths))
    write(out,'upstream34','auxiliary user via auxiliary_rule shared auxiliary_parent user_parent other_parent user_url user_hash',paths)
    hits=set()
    rows=[]
    dup=defaultdict(set)
    cases=[]
    for i,j in sorted(v|t):
        pair=(i,j)
        n,d,k,r,s,p,a,b,m=meta[j]
        u,url,digest=site(j)
        if pair in v:
            assert [url,digest]==[earlier[pair][x] for x in ['url','sha256']]
        supplier=bodies[i]
        token=supplier['name'].split('.')[-1]
        pat=re.compile(r"(?<![\w'])"+re.escape(token)+r"(?![\w'])")
        cited=[z for z in range(a,b+1) if pat.search(lines(p)[z-1].decode())]
        scope,why=notes.get(pair,('instance',SUPPLIERS.get(i)))
        if pair in notes:
            spans(why,a,b)
        if scope=='uses34':
            intervals=re.findall(r'L(\d+)-L(\d+)',why)
            assert cited and all(any(int(x)<=z<=int(y) for x,y in intervals) for z in cited),(pair,cited)
            hits.update((p,z) for z in cited)
            dup[digest].add(j)
        if i in SUPPLIERS and cited:
            print('literal instance name',pair,cited)
        line=[i,j,int(pair in v),int(pair in t),m,k,r,int(s),u,n,d,supplier['target'],supplier['target_sha256'],url,digest,scope,why,' '.join(map(str,cited))]
        rows.append(line)
        if pair in t-v:
            cases.append(line)
    assert len({r[1] for r in rows})==1147 and len({r[8] for r in rows})==998
    assert len({r[8] for r in rows if r[2]})==994
    assert sum(r[7] for r in paths)==552
    assert len(hits)==157 and not any(r[-1] for r in rows if r[-3]=='instance')
    assert sorted(sorted(v) for v in dup.values() if len(v)>1)==[
        [86380,86381],[453968,1006624],[1282231,1282480,1306352],[1307164,1315543,1315850]]
    # Among all field and instance dependencies, check just the five named constants here.
    assert set(db.sql("select src_id,dst_id from e where via='value' and src_id in (86380,86381) and dst_id in (8433,8436,82373,86379,86380)").fetchall())=={
        (86381,8433),(86381,82373),(86381,86380),(86380,8433),(86380,8436),(86380,82373),(86380,86379)}
    cols='body consumer value type mask kind rule shared parent name declaration target target_hash url hash review interpretation named_lines'
    write(out,'direct34',cols,rows)
    write(out,'types34',cols,cases)
    for k in ['uses34','instance',None]:
        sub=[r for r in rows if k is None or r[-3]==k]
        print(k,'pairs, values, types, users, owners, spans, text hashes, named lines',len(sub),sum(r[2] for r in sub),
              sum(r[3] for r in sub),*[len({r[i] for r in sub}) for i in (1,8,13,14)],sum(len(r[-1].split()) for r in sub))
    print('Repeated',len(hits),sorted(sorted(v) for v in dup.values() if len(v)>1))
    print('type-only parents',len({r[8] for r in cases}),len({r[8] for r in cases}-{r[8] for r in rows if r[2]}))
    assert {r[6] for r in cases}=={'self','nested'}
    assert all(r[6]=='self' or r[1] in aux for r in rows)
    assert all(r[6] in {q[8] for q in rows} for r in paths)
    roll=[]
    for i in bodies:
        sub=[r for r in rows if r[0]==i]
        roll.append([i,groups[i],sum(r[2] for r in sub),sum(r[3] for r in sub),sum(r[2]*r[3] for r in sub),
                     sum(1-r[2] for r in sub),len(sub),len({r[8] for r in sub}),sum(r[6]!='self' for r in sub),
                     sum(r[-3]!='instance' for r in sub),sum(r[-3]=='instance' for r in sub)])
    write(out,'reach34','body scope value type both only_type pairs parents auxiliary placements structural',roll)
    write(out,'index34','file records sha256',[[k+'.csv',len(data),sha256((out/(k+'.csv')).read_bytes()).hexdigest()] for k,data in [('direct34',rows),('upstream34',paths)]])


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
