"""Trace the changed theorem paths on the Review 27 reading list."""
import csv
import hashlib
import subprocess
import sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

import numpy as np
from paths import check, connection

PIN='40e56bab026552e089d7afcfeff08d2defb9c005'


def run(work, address, base, bridge, source, out, root):
    rec=root/'receipts'
    db=connection(work)
    assert subprocess.check_output(['git','-C',source,'rev-parse','HEAD']).decode().strip()==PIN
    def table(name, path):
        db.read_csv(str(path),header=True).create_view(name)
    for folder,name,key in [(bridge,'bridges27-digests','fronts.csv'),(base,'nesting-digest','arcs.csv'),(address,'address-digest','pairs.csv'),(rec,'scope-helpers-digest','prefix-arcs.csv')]:
        with (rec/(name+'.csv')).open() as f:
            [r]=[r for r in csv.DictReader(f) if r['file']==key]
            check(folder/key,r['sha256'])
    table('chosen',rec/'bridges27-read.csv')
    table('ad',address/'pairs.csv')
    table('org',base/'arcs.csv')
    table('ext',rec/'prefix-arcs.csv')
    table('full_table',bridge/'fronts.csv')
    db.sql('create table front as select * from full_table')
    db.sql('create table before27 as select c,p from org union all select c,p from ext')
    rows=db.sql('select ordinal,c,left_id,right_id,old_length,length from chosen join ad using(ordinal,c,left_id,right_id) order by ordinal').fetchall()
    assert len(rows)==67 and sum(not r[-2] for r in rows)==20
    N=1484733
    def graph(query):
        data=db.sql('select c::int c,p::int p from '+query+' order by c,p').fetchnumpy()
        x,y=data['c'],data['p']
        assert np.all(x>y) and np.all(np.diff(x.astype('int64')*N+y)>0)
        offset=np.r_[0,np.cumsum(np.bincount(x,minlength=N))]
        return lambda c: y[offset[c]:offset[c+1]]
    old=graph('before27')
    new=graph('front where named=1')

    def shortest(g,x,y,all_routes=False):
        # IDs decrease strictly, so vertices below the destination cannot return.
        d={x:0}
        paths={x:1}
        prev=defaultdict(list)
        todo=[x]
        for u in todo:
            if y in d and d[u]>=d[y]: break
            for v in g(u):
                v=int(v)
                if v<y: continue
                if v not in d:
                    d[v]=d[u]+1
                    paths[v]=0
                    todo.append(v)
                if d[v]==d[u]+1:
                    prev[v].append(u)
                    paths[v]+=paths[u]
        if y not in d: return []
        def back(v):
            if v==x:
                yield [x]
                return
            for u in prev[v]:
                for seq in back(u):
                    yield seq+[v]
        if not all_routes: return next(back(y))
        routes=sorted(back(y))
        assert len(routes)==paths[y] and len(routes)==len(set(map(tuple,routes)))
        return routes

    results=[]
    edges=set()
    for ordinal,c,a,b,d0,d in rows:
        assert a in old(c) and b in old(c) and a in new(c) and b in new(c)
        pre=shortest(old,b,a)
        post=shortest(new,b,a,True)
        assert post and (len(pre)-1 if pre else 0)==d0
        for route in post:
            assert len(route)-1==d and any(y not in old(x) for x,y in zip(route,route[1:]))
            edges.update(zip(route,route[1:]))
        edges.update(zip(pre,pre[1:]))
        edges.update([(c,a),(c,b)])
        results.append((ordinal,c,a,b,pre,post))

    # Delete named vertices from the path search only. No declaration is modified.
    tests=[]
    for ordinal,c,a,b,pre,post in results:
        if pre: continue
        if b==1116232:
            cuts=[(1116188,), (1116194,), (1116188,1116194)]
        elif b==204107:
            cuts=[(204086,), (203978,), (204094,)]
        else: continue
        for cut in cuts:
            route=shortest(lambda node:(u for u in new(node) if u not in cut),b,a)
            assert not set(route).intersection(cut)
            edges.update(zip(route,route[1:]))
            tests.append((ordinal,b,a,cut,route))
    assert len(tests)==36
    targets=defaultdict(set)
    for ordinal,b,a,cut,route in tests:
        if route: targets[cut].add(a)
    assert dict(targets)=={
        (204086,):{203034}, (203978,):{203044,203052,203070},
        (1116188,):{1115531,1115641,1115644,1115646,1115873,1115905,1115963,1115966},
        (1116194,):{1115641,1115644,1115646,1115905}}
    assert next(seq for i,b,a,cut,seq in tests if i==3370179 and cut==(1116188,))==[
        1116232,1116194,1116193,1115966,1115965,1115905]
    via={(c,p):(d,v) for c,p,d,v in db.execute('select c,p,depth,via from front where p=any(?)',[sorted({p for c,p in edges})]).fetchall()}
    nodes=set()
    expanded={}
    for c,p in sorted(edges):
        seq=[c]
        while seq[-1]!=p:
            d,v=via[seq[-1],p]
            assert v<seq[-1]
            seq.append(v)
        assert len(seq)-1==via[c,p][0]
        nodes.update(seq)
        expanded[c,p]=seq

    locations=db.execute("select id,name,file,start_line,end_line,kind,aux_rule from k where origin='project' and id=any(?) order by id",[sorted(nodes)]).fetchall()
    assert {i for i,*_ in locations}==nodes
    named={i for i,n,f,l,h,k,w in locations if k=='theorem' and w=='self'}
    raw=set()
    for (x,y),seq in expanded.items():
        assert x in named and y in named and not named.intersection(seq[1:-1])
        raw.update(zip(seq,seq[1:]))
    db.sql('create table raw_steps(u int,v int)')
    db.executemany('insert into raw_steps values (?,?)',sorted(raw))
    assert set(db.sql("""select u,v from e join raw_steps on src_id=u and dst_id=v
        where via='value'""").fetchall())==raw
    out.mkdir(parents=True,exist_ok=True)
    def emit(name,fields,data):
        with (out/('nested28-'+name+'.csv')).open('w',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(fields.split())
            w.writerows(data)
    files={}
    links=[]
    for i,n,f,l,h,k,w in locations:
        if f not in files:
            blob=subprocess.check_output(['git','-C',source,'show',PIN+':'+f])
            assert blob==(source/f).read_bytes()
            files[f]=blob.splitlines()
        assert 1<=l<=h<=len(files[f])
        span=b'\n'.join(files[f][l-1:h])
        assert span.strip()
        url=f'https://github.com/leanprover-community/riemann-hypothesis/blob/{PIN}/{f}#L{l}-L{h}'
        links.append((i,n,k,w,url,hashlib.sha256(span).hexdigest()))
    emit('nodes','id name kind auxiliary source span_sha256',links)
    def pack(seq): return '>'.join(map(str,seq))
    emit('edges','c p in_previous raw_length raw_route',
         [(u,v,int(v in old(u)),len(seq)-1,pack(seq)) for (u,v),seq in expanded.items()])
    emit('cuts','ordinal right_id left_id excluded reachable shortest_example',
         [(ordinal,b,a,' '.join(map(str,cut)),int(bool(route)),pack(route)) for ordinal,b,a,cut,route in tests])
    previous={}
    for file in ['nesting-register','scope-readings']:
        with (rec/(file+'.csv')).open() as f:
            for r in csv.DictReader(f):
                num=int(r['ordinal'])
                assert num not in previous
                previous[num]=r
    own={867985:'context',967884:'different',1119511:'different',1133905:'context',1359839:'different'}
    notes=[]
    totals=Counter()
    for ordinal,c,a,b,pre,post in results:
        r=previous[ordinal]
        assert (c,a,b)==tuple(int(r[key]) for key in ['c','left_id','right_id'])
        status='shorter' if pre else 'new'
        outer='' if pre else own[c]
        if outer: assert r['first']==r['second']==r['disposition']==outer
        totals[status,r['disposition'],r['disagreement']]+=1
        notes.append([ordinal,c,a,b,status,pack(pre),len(post),'|'.join(map(pack,post)),
                      r['first'],r['second'],r['disposition'],r['disagreement'],outer])
    assert totals==Counter({('new','different','False'):15,('new','context','False'):5,
                            ('shorter','different','False'):26,('shorter','context','False'):21})
    assert (len(edges),len(raw),len(nodes),len(files))==(269,317,206,106)
    assert Counter(len(post) for *_,pre,post in results if not pre)=={1:16,2:3,4:1}
    emit('paths','ordinal c left_id right_id status previous_example shortest_count shortest_routes first second disposition disagreement outer28',notes)
    print('Pairs',len(notes),'projected edges',len(edges),'raw edges',len(raw),'vertices',len(nodes),'source files',len(files))
    print(totals)
    print('Shortest routes',Counter((bool(pre),len(post)) for _,_,_,_,pre,post in results))


def residue_check():
    """Test the exponent cancellation for a cycle of Frobenius translates."""
    tests=0
    for p,n in product((2,3,5,7,11),range(2,10)):
        for mask in range(1<<n):
            starts=[s for s in range(n) if mask>>s & 1]
            if len(starts)<2: continue
            gaps=[(t-s)%n for s,t in zip(starts,starts[1:]+starts[:1])]
            assert sum(gaps)==n and min(gaps)>0
            exponent=sum(p**s*(p**g-1) for s,g in zip(starts,gaps))
            assert exponent==p**starts[0]*(p**n-1)
            tests+=1
    assert tests==4840
    assert (3+9)%(3**2-1)==4  # Omitting the minus ones, starts 0,1.
    print('Cyclic gap checks',tests)


def determinant_check():
    # A determinant transition a from chart 2 to chart 1, and a triangular
    # change of frame B. The exponent on the theta coordinate is zero.
    units=range(1,5)
    count=wrong=0
    for x,y,a,d,theta in product(units,repeat=5):
        for t in range(5):
            det=(x*y-0*t)%5
            d2=d*det*pow(a,-1,5)%5
            weight=pow(theta,0,5)*pow(x,-1,5)*pow(y,-1,5)%5
            assert weight*d2%5==pow(a,-1,5)*d%5
            count+=1
            wrong+=det*d2%5!=pow(a,-1,5)*d%5
    assert (count,wrong)==(5120,2560)
    # Invertibility alone does not imply the diagonal entries are units.
    assert (0*0-1*1)%5!=0
    print('Determinant cases',count,'wrong sign rejected',wrong)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
    residue_check()
    determinant_check()
