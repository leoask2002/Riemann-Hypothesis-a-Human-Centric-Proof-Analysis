"""Compare every pair among the 81 selected suppliers on the five original value graphs."""
from collections import Counter,defaultdict,deque
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import csv,sys
from urllib.parse import quote
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order
from owners37 import BASE,ROOTS,roots
from single32 import check,connection,R,read,save


def rows(path):
    with path.open(newline='') as f:
        yield from csv.DictReader(f)


def graph(db):
    sql="""select distinct src_id as c,dst_id as p from e
        semi join (select id from k where origin='project') a on src_id=a.id
        semi join (select id from k where origin='project') b on dst_id=b.id
        where via='value'"""
    ar=db.sql(sql).fetchnumpy()
    g=csr_matrix((np.ones(len(ar['c']),np.uint8),(ar['c'],ar['p'])),shape=(1484733,)*2)
    assert g.nnz==12601485
    return g


def run(db,g,w,lean,out):
    group,=[r for r in read('partition37') if r['group']=='bypass only']
    ids=list(map(int,group['ids'].split()))
    assert ids==sorted(set(ids)) and len(ids)==81
    records={int(r['kernel']):r for r in rows(R.parent/'read38.csv')}
    assert list(records)==ids
    owners={int(r['kernel']):r for r in read('owners37') if int(r['kernel']) in records}
    hits=defaultdict(set)
    for r in read('statement-anchors'):
        if r['kernel'].isdigit():
            hits[int(r['kernel'])].add(r['id'])
    assert not hits.keys()&records.keys()
    for i in ids:
        a,r=owners[i],records[i]
        assert all(x.strip() for x in r.values())
        assert int(a['value_mask'])==31 and g[int(a['selected']),i]
        assert (r['role']=='forward')==bool(a['forwards'])
        assert (r['role']=='definition')==(a['kind']=='def')
    print('readings',Counter(r['role'] for r in records.values()),flush=True)

    # Walk to all users. A short path to an export can skip an earlier joint use.
    rev=g.T.tocsr()
    reaches=defaultdict(set)
    for i in ids:
        for c in breadth_first_order(rev,i,return_predecessors=False):
            reaches[int(c)].add(i)
    mask=Counter()
    for j,n in enumerate(ROOTS):
        start=roots()[n]['id']
        assert reaches[start]==set(ids)
        # Walking just the induced graph is sufficient. Every intermediate
        # point on a path to one of the 81 is itself a user of that supplier.
        q=[start]
        while q:
            c=q.pop()
            if mask[c]&(1<<j):
                continue
            mask[c]|=1<<j
            q.extend(int(p) for p in g.indices[g.indptr[c]:g.indptr[c+1]] if p in reaches)
    active=sorted(c for c in reaches if mask[c])
    assert all(mask[i]==31 for i in ids)
    children={c:sorted(int(p) for p in g.indices[g.indptr[c]:g.indptr[c+1]] if mask[p]) for c in active}
    # Kahn order and an independent forward reconstruction on the induced DAG.
    dependents=defaultdict(list)
    for c in active:
        for p in children[c]:
            dependents[p].append(c)
    left={c:len(children[c]) for c in active}
    q=deque(c for c in active if not left[c])
    found={}
    first=defaultdict(list)
    paths={}
    while q:
        c=q.popleft()
        found[c]={c} if c in records else set()
        if c in records:
            paths[c,c]=(c,)
        downstream=set()
        for p in children[c]:
            assert p in found and mask[p]&mask[c]==mask[c]
            found[c].update(found[p])
            downstream.update(combinations(sorted(found[p]),2))
        assert found[c]==reaches[c]
        for i in found[c]-{c}:
            paths[c,i]=min((paths[p,i]+(c,) for p in children[c] if i in found[p]),key=lambda a:(len(a),a))
        for i,j in combinations(sorted(found[c]),2):
            if (i,j) not in downstream:
                first[i,j].append(c)
        for u in dependents[c]:
            left[u]-=1
            if not left[u]:
                q.append(u)
    assert len(found)==len(active) and len(first)==3240
    print('all nodes, active, edges, masks',len(reaches),len(active),sum(map(len,children.values())),Counter(mask[c] for c in active))
    print('first meetings per pair',Counter(map(len,first.values())),flush=True)

    # Tie the declarations to the low-input and pair inventories without
    # treating inspection of one theorem as review of all its input pairs.
    check(w/'single-index32.csv',read('index32')[0]['sha256'])
    check(w/'fronts.csv',read('bridges27-digests')[0]['sha256'])
    low={int(r['c']):r for r in rows(w/'single-index32.csv') if int(r['c']) in found}
    front=defaultdict(set)
    db.read_csv(str(w/'fronts.csv'),header=True).create_view('front')
    for c,p in db.execute('select c,p from front where named=1 and c in (select unnest(?))',[active]).fetchall():
        front[c].add(p)
    named=set()
    relays=set()
    loc={}
    for i,n,d,kind,rule,path,a,b,vt in db.execute("""select id,name,decl,kind,aux_rule,file,start_line,end_line,value_tree
                          from k where id in (select unnest(?)) order by id""",[active]).fetchall():
        assert path.startswith('src/') and '..' not in Path(path).parts
        content=(lean/path).read_bytes().split(b'\n')
        data=b'\n'.join(content[a-1:b])
        assert data.strip() and 1<=a<=b<=len(content)-int(not content[-1])
        url=BASE+quote(path,safe='/')+f'#L{a}-L{b}'
        loc[i]=[kind,rule,n,url,sha256(data).hexdigest()]
        if rule=='self' and kind=='theorem':
            named.add(i)
            if vt==1:
                relays.add(i)
            assert (len(front[i])<2)==(i in low),(i,len(front[i]))
    reviewed={int(r['c']) for r in read('decisions31')}
    selected={int(r['body']) for r in read('body32')}
    census=[]
    for i in ids:
        r,a=records[i],owners[i]
        u=int(a['selected'])
        assert (i in relays)==bool(a['forwards'])
        assert loc[i][3]==a['target'] and loc[u][3]==a['consumer']
        bucket='definition' if i not in named else 'low' if i in low else 'pairs'
        m=len(front[i])
        census.append([i,a['items'],a['name'],r['role'],a['target'],u,loc[u][2],a['consumer'],a['forwards'],
             bucket,m if i in named else '',m*(m-1)//2 if i in named else '',int(i in reviewed),int(i in selected),
             len(dependents[i]),' '.join(map(str,dependents[i])),*[r[k] for k in ['inference','use','limit','prior']]])
    save(out,'inventory38','kernel commentary name role target selected user consumer forwards bucket projected pairs review31 selection32 direct_value users inference use limit prior',census)
    print('census',Counter((r[3],r[9]) for r in census),'pair slots',sum(r[11] or 0 for r in census),
          'previous',sum(r[12] for r in census),sum(r[13] for r in census),'uses',sum(r[14] for r in census))
    save(out,'dag38','node mask inputs suppliers labels kind attribution name url sha256',
        [[i,mask[i],' '.join(map(str,children[i])),' '.join(map(str,sorted(found[i]))),' '.join(sorted(hits[i])),*loc[i]] for i in active])
    data=[]
    for (i,j),cs in sorted(first.items()):
        bits=0
        for c in sorted(cs):
            bits|=mask[c]
            u,v=paths[c,i],paths[c,j]
            assert not set(u[:-1])&set(v[:-1])
            if i in found[j] or j in found[i]:
                assert c in (i,j) and len(cs)==1
            direct=max(len(u),len(v))==2 and min(len(u),len(v))==2
            data.append([i,j,c,mask[c],len(cs),int(c in (i,j)),int(direct),int({i,j}<=front[c]),
                      len(u)-1,len(v)-1,' '.join(map(str,u)),' '.join(map(str,v))])
        assert bits==31
    save(out,'joins38','i j meeting mask choices nested direct projected_pair left_depth right_depth left_path right_path',data)
    print('meeting rows, distinct sites, nested, direct, projected',len(data),len({r[2] for r in data}),*(sum(r[j] for r in data) for j in [5,6,7]))
    agg=Counter(r[2] for r in data if not r[5])
    by=sorted(agg,key=lambda c:(-agg[c],c))
    save(out,'sites38','node meetings direct mask statement_labels kind attribution name url sha256',
         [[c,agg[c],sum(r[6] for r in data if c==r[2]),mask[c],' '.join(sorted(hits[c])),*loc[c]] for c in by])
    print('largest sites',[(c,loc[c][2],agg[c]) for c in by[:7]])
    print('direct sites',[(r[0],r[1],r[2]) for r in data if r[6]][:18])
    keys=['dag38','joins38']
    save(out,'index38','file rows sha256',[[k+'.csv',sum(1 for _ in rows(out/(k+'.csv'))),sha256((out/(k+'.csv')).read_bytes()).hexdigest()] for k in keys])


if __name__=='__main__':
    work,w,lean,out=map(Path,sys.argv[1:])
    db=connection(work)
    run(db,graph(db),w,lean,out)
