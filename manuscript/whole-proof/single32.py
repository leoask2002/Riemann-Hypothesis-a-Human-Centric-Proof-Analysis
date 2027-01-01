"""Reconstruct the five body cones and audit consumers outside the theorem pair index."""
import csv
from collections import Counter
import re
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order

from paths import ROOTS, connection, check

R=Path(__file__).resolve().parent/'receipts'


def read(name):
    with (R/(name+'.csv')).open(newline='') as stream:
        return list(csv.DictReader(stream))


def save(out,name,keys,rows):
    with (out/(name+'.csv')).open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(keys.split())
        writer.writerows(rows)


def run(work,w,lean,out):
    out.mkdir(exist_ok=True,parents=True)
    db=connection(work)
    def q(s):
        return db.sql(s).fetchall()
    for row in read('bridges27-digests'):
        if row['file']=='fronts.csv':
            check(w/row['file'],row['sha256'])
    db.read_csv(str(w/'fronts.csv'),header=True).create_view('front')
    db.sql("""create table named as select id c from k
              where kind='theorem' and origin='project' and aux_rule='self'""")
    N=q('select count(*) from k')[0][0]
    nodes=db.sql('select c from named order by c').fetchnumpy()['c']
    assert len(nodes)==651774 and N==1484733
    ar=db.sql('select c,p from front where named=1 order by c,p').fetchnumpy()
    x,y=ar['c'],ar['p']
    graph=csr_matrix((np.ones(len(x),np.uint8),(x,y)),shape=(N,N))
    assert graph.nnz==len(x) and np.all(np.isin(y,nodes))
    degree=np.diff(graph.indptr).astype(np.int64)
    masks=np.zeros(N,np.uint8)
    for i,root in enumerate(ROOTS):
        [(start,)]=db.execute('select id from k where name=?',[root]).fetchall()
        masks[breadth_first_order(graph,start,return_predecessors=False)]|=1<<i
    assert nodes[masks[nodes]==0].tolist()==[333844,1007346]
    assert np.count_nonzero(masks)==651772
    db.sql("""create table direct as select src_id c,dst_id p,k.origin as lib,
                   coalesce(k.aux_rule='self',false) as main
             from e join k on k.id=dst_id semi join named on named.c=src_id
             where via='value' and k.kind='theorem'""")
    data=db.sql("""select c,countif(lib='project' and main) proj,
              countif(lib<>'project') imp,countif(lib='project' and not main) aux
              from direct group by c order by c""").fetchnumpy()
    def counts(key):
        a=np.zeros(N,np.int64)
        a[data['c']]=data[key]
        return a
    p,h,aux=map(counts,['proj','imp','aux'])
    assert np.all(p<=degree)
    assert (p.sum(),(h+p).sum(),np.count_nonzero(h+p>=2))==(1426636,16134262,576028)
    assert q("""select count(*) from direct d anti join (select c,p from front where named=1) f using (c,p)
                where lib='project' and main""")==[(0,)]
    assert q("select distinct aux_rule from k where kind='theorem' and origin<>'project'")==[(None,)]
    # Contract only successors of outdegree one. A remaining cycle fails the bound.
    last=np.arange(N)
    length=np.zeros(N,np.int32)
    one=np.flatnonzero(degree==1)
    last[one]=graph.indices[graph.indptr[one]]
    length[one]=1
    for _ in range(N.bit_length()+1):
        active=one[degree[last[one]]==1]
        if not len(active):
            break
        nxt=last[active]
        length[active]+=length[nxt]
        last[active]=last[nxt]
    assert not np.any(degree[last[one]]==1)
    assert np.all(masks[x]&masks[y]==masks[x])
    prior=read('bridges27-roots')
    rows=[]
    for j,tag in enumerate(['union',*ROOTS]):
        hit=masks>0 if not j else (masks&(1<<(j-1)))!=0
        v=degree[hit]
        assert (len(v),v.sum(),(v*(v-1)//2).sum())==tuple(int(prior[j][k]) for k in ['named','arcs','pairs'])
        for d in [0,1,2]:
            a=np.flatnonzero(hit&(np.minimum(2,degree)==d))
            i,g,u=h[a],degree[a],p[a]
            row=[tag,d,len(a),(u==0).sum(),u.sum(),g.sum(),i.sum(),aux[a].sum(),
                 (i==0).sum(),(i==1).sum(),(i>=2).sum(),(i+g>=2).sum(),
                 (g*(g-1)//2).sum(),(i*(i-1)//2).sum(),(u*i).sum(),(g*i).sum(),
                 (degree[last[a]]==0).sum(),length[a].max()]
            rows.append(row)
            if not j:
                print(row)
    save(out,'census32','root degree_capped_2 bodies no_direct_project direct_project projected imported project_aux no_import one_import multiple_imports two_or_more_augmented projected_pairs import_pairs direct_mixed projected_mixed ends_at_zero longest_single_run',rows)
    # A compact, reproducible index, kept outside the source repository.
    thin=nodes[(masks[nodes]>0)&(degree[nodes]<2)]
    assert len(thin)==349840
    def table():
        for t in thin:
            yield [t,masks[t],degree[t],p[t],h[t],aux[t],graph.indices[graph.indptr[t]] if degree[t] else '',last[t],length[t]]
    save(out,'single-index32','c mask projected direct_project imported project_aux next end length',table())
    digest=sha256((out/'single-index32.csv').read_bytes()).hexdigest()
    save(out,'index32','file rows sha256',[['single-index32.csv',len(thin),digest]])
    print('Index',digest)
    tags={int(r['c']):r['records'] for r in read('paths30-consumers')}
    special=sorted(map(int,set(tags).intersection(thin)))
    assert len(tags)==171 and len(special)==61
    assert set(tags)-set(nodes)=={88181,142798,142831}
    assert all(masks[c]==31 for c in special)
    sites={int(r['id']):r for r in read('paths30-sites')}
    cons={}
    for r in read('paths30-links'):
        c=int(r['c'])
        if c in special and r['role']=='supplier':
            cons.setdefault(c,set()).add(int(r['adjacent']))
    cons[203032]={203033}
    assert set(cons)==set(special)
    places=set(special)|set.union(*cons.values())
    pins={}
    for c,name,file,a,b in q('select id,name,file,start_line,end_line from k where id in '+str(tuple(places))):
        s=(lean/file).read_text().splitlines()[a-1:b]
        url='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/'+file+f'#L{a}-L{b}'
        pins[c]=(name,url,sha256('\n'.join(s).encode()).hexdigest())
        if c in sites:
            assert pins[c]==tuple(sites[c][k] for k in ['name','url','span_sha256'])
    db.sql('create temporary table pairs(c int,p int)')
    edges={(d,c) for c in special for d in cons[c]}
    db.executemany('insert into pairs values(?,?)',sorted(edges))
    assert set(q("select c,p from pairs join e on (src_id=c and dst_id=p) where via='value'"))==edges
    records=[]
    for d,c in sorted(edges,key=lambda x:(x[1],x[0])):
        records.append([c,tags[c],degree[c],p[c],h[c],aux[c],last[c],length[c],*pins[c],d,*pins[d]])
    save(out,'body32','body scope projected direct_project imported project_aux end length name target target_sha256 consumer user application consumer_sha256',records)
    details=q("""select c,lib,string_agg(p::varchar,' ' order by p) from direct where c in """
              +str(tuple(special))+" and lib<>'project' group by all order by all")
    assert sum(len(z.split()) for _,_,z in details)==h[special].sum()
    save(out,'imports32','body origin supplier_ids',details)
    # One source reading per body, irrespective of the number of consumers.
    notes=read('targets32')
    check(R/'targets32.csv','3a62b1ea17524ebce3bcb2912f73e8d483ae7e87c7ce951e9d45b2611e572a46')
    assert [int(t['body']) for t in notes]==special
    assert Counter(t['scope'] for t in notes)=={'composition':19,'operation':16,'relay':26}
    for t in notes:
        u=pins[int(t['body'])][1].split('#L')[1]
        lo,hi=map(int,u.split('-L'))
        spans=re.findall(r'L(\d+)(?:-L(\d+))?',t['steps'])
        assert t['seek'] and spans and all(lo<=int(a)<=int(b or a)<=hi for a,b in spans)
    assert len(edges)==62 and sum(degree[special]==0)==33 and h[special].sum()==2436
    assert int(sum(r[12]+r[13]+r[15] for r in rows[:3]))==611826997
    print('Priority',len(special),len(edges),sum(degree[special]==0),h[special].sum(),
          sum(h[special]>=2),sum((h+degree)[special]>=2),sum(h[special]*(h[special]-1)//2),sum(degree[special]*h[special]))


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
