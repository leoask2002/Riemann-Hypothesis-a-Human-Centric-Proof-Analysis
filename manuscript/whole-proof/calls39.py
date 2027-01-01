"""Reconcile all 344 direct pairs, the 302 value routes and the 221 further readings."""
from collections import Counter, defaultdict
from hashlib import sha256
import csv, re, sys
from pathlib import Path
from urllib.parse import quote
from single32 import R, read, save, check, connection
from owners37 import BASE


def rows(p):
    with p.open(newline='') as f:
        yield from csv.DictReader(f)


def run(lean,work,w,out):
    out.mkdir(exist_ok=True,parents=True)
    for r in read('index38'):
        check(w/r['file'],r['sha256'])
    check(w/'direct37.csv',next(r['sha256'] for r in read('index37') if r['file']=='direct37.csv'))
    dag={r['node']:r for r in rows(w/'dag38.csv')}
    inv={r['kernel']:r for r in read('inventory38')}
    prior={(i,r['selected']) for i,r in inv.items()}
    live={(i,j) for i,r in inv.items() for j in r['users'].split()}
    direct={(r['supplier'],r['user']):int(r['flags']) for r in rows(w/'direct37.csv') if r['supplier'] in inv}
    assert len(inv)==len(prior)==81 and prior<live<direct.keys()
    assert live=={(i,j) for j,r in dag.items() for i in r['inputs'].split() if i in inv}
    assert len(direct)==344 and len(live)==302
    db=connection(work)
    full={(str(i),str(j)):int(f) for i,j,f in db.execute("""
      select dst_id,src_id,sum(case via when 'value' then 2 when 'type' then 1 else 8 end)
      from e where dst_id in (select unnest(?)) group by dst_id,src_id""",[list(map(int,inv))]).fetchall()}
    assert full==direct
    nodes={int(x) for pair in direct for x in pair}
    loc={}
    for k,n,kind,owner,file,l,h,mask in db.execute("""
        select id,name,kind,aux_rule,file,start_line,end_line,thm_mask from k
        where id in (select unnest(?))""",[sorted(nodes)]).fetchall():
        i=str(k)
        assert file.startswith('src/') and '..' not in file.split('/')
        src=(lean/file).read_bytes().split(b'\n')
        assert 1<=l<=h<=len(src)-int(not src[-1])
        url=BASE+quote(file,safe='/')+f'#L{l}-L{h}'
        digest=sha256(b'\n'.join(src[l-1:h])).hexdigest()
        if i in dag:
            assert (url,digest)==(dag[i]['url'],dag[i]['sha256'])
        loc[i]=(n,kind,owner,url,digest,l,h,mask,src[l-1:h])
    assert len(loc)==len(nodes)
    notes={}
    for table,total in [('family39',130),('slope39',76),('other39',15)]:
        rr=list(rows(R.parent/(table+'.csv')))
        assert len(rr)==total
        print(table,Counter(a['role'] for a in rr))
        for ix,r in enumerate(rr,2):
            i,j=r['supplier'],r['user']
            assert len(r)==6 and all(t and t.strip() for t in r.values())
            assert (i,j) not in notes and (i,j) in live-prior
            _,_,_,url,_,l,h,_,src=loc[j]
            refs=[]
            for t in r['lines'].split():
                a,b=map(int,re.fullmatch(r'(\d+)-(\d+)',t).groups())
                assert l<=a<=b<=h and b'\n'.join(src[a-l:b-l+1]).strip(),(i,j,l,h,t)
                refs.append(url.split('#')[0]+f'#L{a}-L{b}')
            notes[i,j]=(table+'.csv#L'+str(ix),r['lines'],r['role'],r['inference'],r['limit'])
    assert set(notes)==live-prior
    p=defaultdict(set)
    rec=[]
    other=[]
    for i,j in sorted(direct,key=lambda t:tuple(map(int,t))):
        row=inv[i]
        n,kind,aux,c,digest,l,h,mask,_=loc[j]
        flags=direct[i,j]
        assert loc[i][3]==row['target'] and flags in (1,2,3)
        if (i,j) in prior:
            assert c==row['consumer']
            origin,lines,role,statement,limit='read38.csv',str(l)+'-'+str(h),'selected',row['use'],row['limit']
        elif (i,j) in notes:
            origin,lines,role,statement,limit=notes[i,j]
        else:
            origin=lines=statement=limit=''
            role='type-only' if flags==1 else 'outside value routes'
            other.append([i,j,flags,mask,n,c,role])
        if (i,j) in live:
            assert flags&2 and j in dag
            p[i,c].add(j)
        rec.append([i,j,flags,mask,dag[j]['mask'] if j in dag else 0,kind,aux,
                    row['target'],c,digest,origin,lines,role,statement,limit])
    print('flags',Counter(direct.values()),'outside',Counter((r[2],r[3]) for r in other))
    print('distinct live users, spans, pairs by span, multiple kernels per span',len({j for _,j in live}),
          len({c for _,c in p}),len(p),Counter(len(v) for v in p.values()))
    print('other users, spans, pairs by span',len({j for _,j in notes}),len({loc[j][3] for _,j in notes}),
          len({(i,loc[j][3]) for i,j in notes}))
    print('nonvalue',[(r[0],r[1],r[3]) for r in other if r[2]==2])
    assert len(other)==42 and Counter(r[-1] for r in other)=={'type-only':39,'outside value routes':3}
    assert len({j for _,j in notes})==211
    save(out,'calls39','supplier user flags full_mask value_mask kind attribution target consumer consumer_sha256 review lines role inference limit',rec)
    save(out,'periphery39','supplier user flags full_mask name consumer reason',other)
    meetings=list(rows(w/'joins38.csv'))
    both=[r for r in meetings if r['direct']=='1']
    assert len(both)==30
    annotated=[]
    for r in both:
        i,j,k=r['i'],r['j'],r['meeting']
        assert (i,k) in live and (j,k) in live
        def rel(x):
            return notes[x,k][2] if (x,k) in notes else 'selected'
        annotated.append([i,j,k,rel(i),rel(j),r['projected_pair'],loc[k][3]])
    print('direct meetings',Counter(r[2] for r in annotated))
    save(out,'joint39','first second user first_role second_role projected_pair consumer',annotated)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
