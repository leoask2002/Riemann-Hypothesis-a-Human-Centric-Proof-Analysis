"""Check exact theorem projection and produce certificates of recovered references."""
import csv
import hashlib
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from paths import ROOTS, connection, check

HERE=Path(__file__).resolve().parent
R=HERE/'receipts'
N=1484733
TOTAL=58028980
BASE=4880686
EXPANDED=4887207


def rows(file):
    with file.open(newline='') as f:
        return list(csv.DictReader(f))


def save(out,name,fields,data):
    with (out/('bridges27-'+name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(data)


def counts(t,c,a,b):
    _,entry,size,_=t
    def inside(x):
        return (entry[c]<=entry[x])&(entry[x]<entry[c]+size[c])
    return np.where(entry[c]<0,3,inside(a).astype(int)+inside(b))


def tree(path):
    return np.memmap(path,dtype='<i4',mode='r',shape=(4,N+1))


def run(work,index,z,v,out):
    out.mkdir(parents=True,exist_ok=True)
    db=connection(work)
    for name,folder in [('address-digest',index),('nesting-digest',z),('scope-helpers-digest',R),
                        ('scope-digests',v),('scope-changes',v),('scope-expand-digest',v)]:
        for r in rows(R/(name+'.csv')):
            if name!='scope-digests' or r['file'].startswith('body'):
                check(folder/r['file'],r['sha256'])
    ids=db.sql("select id from k where kind='theorem' and origin='project' and aux_rule='self' order by id")
    ids.write_csv(str(out/'named.csv'),header=True)
    named=ids.fetchnumpy()['id']
    assert len(named)==651774
    is_named=np.zeros(N+1,bool);is_named[named]=True
    roots=[db.execute('select id from k where name=?',[r]).fetchone()[0] for r in ROOTS]
    assert roots==[1484704,1484707,1484709,1484723,1484728]
    subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra',HERE/'bridges27.cpp','-o',out/'build'],check=True)
    subprocess.run([out/'build',v/'body.bin',z/'arcs.csv',R/'prefix-arcs.csv',out],check=True)
    analyse(db,roots,named,is_named,index,z,v,out)


def analyse(db,roots,named,is_named,index,z,v,out):
    for table,file in [('front',out/'fronts.csv'),('base',z/'arcs.csv'),('extra',R/'prefix-arcs.csv'),
                       ('idx',index/'pairs.csv'),('old',z/'distances.csv'),('exp',v/'expansion.csv'),
                       ('newidx',R/'prefix-pairs.csv'),('comp',v/'comparison.csv')]:
        db.read_csv(str(file),header=True).create_view(table)
    db.sql('create table ar as select c::int c,p::int p,depth::int depth,via::int via from front where named=1')
    db.sql('create table prefix as select * from base union all select * from extra')
    assert db.sql('select count(*) from prefix anti join ar using(c,p)').fetchone()==(0,)
    assert db.sql('select count(*) from prefix pr join ar using(c,p) where pr.depth<ar.depth').fetchone()==(0,)
    db.sql('create table delta as select * from ar anti join prefix using(c,p)')
    print('New edges',db.sql('select count(*),count(distinct c),count(distinct p) from delta').fetchone(),flush=True)
    save(out,'entries','origin kind auxiliary added distinct_entry_points',db.sql("""
        select origin,kind,aux_rule,count(*),count(distinct via) from delta d join k on via=k.id
        group by all order by all""").fetchall())
    arr=db.sql('select c,p from ar order by c,p').fetchnumpy()
    orig,inputs=arr['c'],arr['p']
    degree=np.bincount(orig,minlength=N)
    offsets=np.concatenate(([0],np.cumsum(degree)))
    sizes=degree*(degree-1)//2
    start=np.concatenate(([0],np.cumsum(sizes)))
    assert start[-1]==TOTAL and degree.max()==351
    packed=orig.astype(np.int64)*N+inputs
    assert (np.diff(packed)>0).all()
    def position(c,a,b):
        def index(x):
            idx=np.searchsorted(packed,c.astype(np.int64)*N+x)
            assert np.array_equal(orig[idx],c) and np.array_equal(inputs[idx],x)
            return idx-offsets[c]
        i,j=index(a),index(b)
        assert np.all(i<j)
        return start[c]+j*(j-1)//2+i
    hops=np.memmap(out/'distances.u8',mode='r',dtype='u1')
    assert len(hops)==TOTAL and hops.max()==44
    hist=np.bincount(hops)
    assert hist[0]==50644672
    pos=np.add.reduceat((hops>0).astype(np.int32),start[:-1][sizes>0])
    nested=np.zeros(N,dtype=np.int64)
    nested[sizes>0]=pos
    assert nested.sum()==TOTAL-hist[0]
    labels=['union',*ROOTS]
    root_rows=[]
    masks=np.zeros(N,dtype=np.int32)
    for i,name in enumerate(labels):
        full=tree(v/f'body{i}.bin')
        proj=tree(out/f'all{i}.bin')
        chosen=is_named.copy()
        if i==0: chosen[N]=True
        hit=(full[0]>=0)&chosen
        assert np.array_equal(hit,proj[0]>=0)
        # For a retained vertex the nearest retained ancestor in the full tree
        # must agree with the parent computed on the new graph, including roots.
        nodes=np.flatnonzero(hit)
        near=full[0,nodes].copy()
        for _ in range(100):
            move=~chosen[near]
            if not move.any(): break
            near[move]=full[0,near[move]]
        assert np.array_equal(near,proj[0,nodes])
        found=hit[:N]
        # All projected edges agree on whether the consumer dominates
        # this input. This simultaneously checks both bits of every triple.
        def dominates(t):
            _,p,s,_=t
            return (p[orig]>=0)&(p[orig]<=p[inputs])&(p[inputs]<p[orig]+s[orig])
        assert np.array_equal(dominates(full),dominates(proj))
        if i: masks[found]|=1<<(i-1)
        root_rows.append([name,found.sum(),degree[found].sum(),sizes[found].sum(),nested[found].sum(),
                          np.count_nonzero(near!=full[0,nodes]),0])
    assert named[masks[named]==0].tolist()==[333844,1007346]
    assert degree[333844]==2 and degree[1007346]==0
    save(out,'roots','root named arcs pairs nested skipped_parents discrepancies',root_rows)
    print('Reach',root_rows[0],flush=True)
    # Stable ordinals from Reviews 22 and 26, independent of the new ordering.
    db.sql("""create table idx2 as select ordinal,c,left_id,right_id from idx union all
         select 4880686+row_number() over(order by c,left_id,right_id),c,left_id,right_id from newidx""")
    q=db.sql("""select q.ordinal::int ord,q.c::int c,q.left_id::int a,q.right_id::int b,
                coalesce(exp.prefix_distance,old.right_to_left)::int prev
                from idx2 q left join old using(ordinal) left join exp using(ordinal,c,left_id,right_id)
                order by ordinal""").fetchnumpy()
    c,a,b,prior=[q[k] for k in ['c','a','b','prev']]
    idx=position(c,a,b)
    assert np.array_equal(q['ord'],np.arange(1,EXPANDED+1)) and len(np.unique(idx))==EXPANDED
    assert np.sum(prior>0)==503826
    current=hops[idx]
    assert np.all((prior==0)|((current>0)&(current<=prior)))
    prefix=tree(out/'prefix0.bin'); full=tree(v/'body0.bin'); proj=tree(out/'all0.bin')
    d0=counts(prefix,c,a,b); d1=counts(proj,c,a,b)
    assert np.array_equal(d1,counts(full,c,a,b)) and np.all(d0>=d1)
    changed=np.flatnonzero(d0!=d1)
    # The two tables from Review 26 give an independent list of the 90,063.
    checkset=db.sql("""select ordinal,c,left_id,right_id,coalesce(try_cast(theorem_count as int),3) prev,
                body_count from comp anti join exp using(ordinal)
                union all select ordinal,c,left_id,right_id,prefix_count,body_count from exp
                where prefix_count<>body_count order by ordinal""").fetchnumpy()
    assert len(changed)==90063
    for col,arr in zip(['ordinal','c','left_id','right_id','prev','body_count'],[q['ord'],c,a,b,d0,d1]):
        assert np.array_equal(checkset[col],arr[changed])
    masks_prev=np.zeros(EXPANDED,bool)
    masks_prev[[int(r['ordinal'])-1 for key in ('nesting-register','scope-readings')
                for r in rows(R/(key+'.csv'))]]=True
    assert masks_prev.sum()==5806
    parts=[('original',q['ord']<=BASE),('prefix_extra',q['ord']>BASE),
           ('review26',q['ord']>0),('read',masks_prev)]
    outcomes=[]
    distances=[]
    for label,sel in parts:
        count=lambda x:int(np.count_nonzero(sel&x))
        outcomes.append([label,sel.sum(),count(d0==3),count((d0<3)&(d0>d1)),count(d0!=d1),
                         count(prior>0),count(current>0),count((prior==0)&(current>0)),
                         count((prior>0)&(current<prior))])
        distances.append(np.bincount(current[sel],minlength=len(hist)))
    save(out,'changes','population pairs previously_absent previously_inflated resolved nested_before nested_after new_paths shortened',outcomes)
    save(out,'distances','hops original prefix_extra review26 read others exported',
         [[i,*row,hist[i]-row[2],hist[i]] for i,row in enumerate(zip(*distances))])
    print('Dispositions',outcomes,flush=True)
    save(out,'read','ordinal c left_id right_id old_length length',[
        [i+1,c[i],a[i],b[i],prior[i],current[i]] for i in np.flatnonzero(masks_prev&(prior!=current))])
    # Construct a path avoiding each formerly separating consumer. At each
    # step at least one parent is reachable without it, since ID order is strict.
    parents=csr_matrix((np.ones(len(orig),np.uint8),(inputs,orig)),shape=(N,N))
    rootset=set(roots)
    certs={}
    _,tin,size,_=proj
    def cert(block,x):
        key=(block,int(x))
        if key in certs: return certs[key][0]
        def ok(u):
            return tin[u]>=0 and (block<0 or not tin[block]<=tin[u]<tin[block]+size[block])
        seq=[int(x)]
        while seq[-1] not in rootset:
            i=seq[-1]
            assert ok(i)
            u=next(int(j) for j in parents.indices[parents.indptr[i]:parents.indptr[i+1]] if ok(j))
            assert i<u
            seq.append(u)
        assert ok(seq[-1]) and block not in seq
        certs[key]=(len(certs)+1,list(reversed(seq)))
        return certs[key][0]
    def lost(u,x):
        return prefix[1,u]<=prefix[1,x]<prefix[1,u]+prefix[2,u] and not tin[u]<=tin[x]<tin[u]+size[u]
    with (out/'resolved.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('ordinal c left_id right_id previous exact consumer_route left_route right_route'.split())
        for i in changed:
            u=int(c[i])
            if d0[i]==3:
                links=[cert(-1,u),0,0]
            else:
                links=[0,*[cert(u,x) if lost(u,x) else 0 for x in (a[i],b[i])]]
                assert sum(bool(j) for j in links)==d0[i]-d1[i]
            w.writerow([i+1,u,a[i],b[i],d0[i],d1[i],*links])
    pairs=set()
    with (out/'routes.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('route avoid destination steps sequence'.split())
        for (cut,dest),(k,seq) in certs.items():
            w.writerow([k,cut,dest,len(seq)-1,'>'.join(map(str,seq))])
            pairs.update(zip(seq,seq[1:]))
    print('Routes',len(certs),'edges',len(pairs),flush=True)
    db.read_csv(str(out/'routes.csv'),header=True).create_view('routes')
    db.sql('create table walk as select route,unnest(string_split(sequence,\'>\'))::int node,generate_subscripts(string_split(sequence,\'>\'),1) j from routes')
    db.sql('create table steps as select route,node c,lead(node) over(partition by route order by j) p from walk')
    assert db.sql('select count(*) from steps anti join ar using(c,p) where p is not null').fetchone()==(0,)
    assert db.sql('select count(distinct route) from steps join delta using(c,p)').fetchone()==(len(certs),)
    save(out,'witnesses','kind routes shortest_emitted longest_emitted',db.sql("""
        select case when avoid<0 then 'missing' else 'inflated' end,count(*),min(steps),max(steps)
        from routes group by all order by all""").fetchall())
    priority=[]
    labels='G31 G08 G13 G14 G17 J09 J12 J14 J16 J18 J20'.split()
    sites=rows(R/'scope-placements.csv')
    before=np.bincount(db.sql('select c from prefix').fetchnumpy()['c'],minlength=N)
    for key in labels:
        [rec]=[r for r in sites if r['id']==key]
        for i in dict.fromkeys(int(rec[k]) for k in ('left_id','right_id','meeting')):
            name,kind=db.execute('select name,kind from k where id=?',[i]).fetchone()
            if not is_named[i]:
                priority.append([key,i,name,kind,*['']*6]);continue
            w=before[i]
            priority.append([key,i,name,kind,w,degree[i],w*(w-1)//2,sizes[i],nested[i],masks[i]])
    save(out,'priority','label id name kind prefix_inputs inputs prefix_pairs pairs nested mask',priority)
    # G31 and J12 include definitions as endpoints. Keep their own first
    # hits separate from the theorem-only consumer denominator.
    probes=[('G31',142831,89418),('G31',142831,89420),('G31',144635,89418),
            ('G31',144635,89420),('G08',1038944,88175),('G13',1361234,1275422),
            ('G14',1359914,1334145),('G17',240310,88151),('J12',88181,88151),
            ('J16',242365,136521),('J18',968290,134642),('J20',245508,141797),
            ('type-only',333844,89231)]
    samples=[];nodes=set()
    db.sql("create table probe_front as select * from front where p in ("+
           ",".join(map(str,sorted({p for _,_,p in probes})))+")")
    for label,x,y in probes:
        seq=[x]
        while seq[-1]!=y:
            [(via,depth)]=db.execute('select via,depth from probe_front where c=? and p=?',[seq[-1],y]).fetchall()
            assert via<seq[-1] and (via==y or not is_named[via])
            if len(seq)==1: length=depth
            seq.append(via)
        assert len(seq)-1==length
        samples.append([label,x,y,length,'>'.join(map(str,seq))])
        nodes.update(seq)
    save(out,'examples','label c p length raw_route',samples)
    locations=db.execute("select id,name,file,start_line,end_line,kind,aux_rule from k where id=any(?) order by id",[sorted(nodes)]).fetchall()
    save(out,'locations','id name file lo hi kind auxiliary',locations)
    files=['fronts.csv','distances.u8','resolved.csv','routes.csv']
    def metadata(file):
        path=out/file
        with path.open('rb') as f:
            return [file,path.stat().st_size,hashlib.file_digest(f,'sha256').hexdigest()]
    save(out,'digests','file bytes sha256',[metadata(file) for file in files])


if __name__=='__main__':
    if not __debug__: raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
