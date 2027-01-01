"""Reproduce the original users and dependencies of each additional November declaration."""
from collections import Counter,defaultdict
from pathlib import Path
from urllib.parse import quote
from hashlib import sha256
import csv,sys,json
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order
from paths import ROOTS,connection,check,load_graph
from single32 import read,save,R

BASE='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/'
LABELS='G31 G08 G13 G14 G17 J09 J12 J14 J16 J18 J20'.split()


def graphs(db):
    meta=db.sql("select id,origin='project' as keep,thm_mask,depth from k order by id").fetchnumpy()
    n=len(meta['id'])
    assert np.array_equal(meta['id'],np.arange(n))
    G,size,block=load_graph(db,n)
    assert (size,block,G.nnz)==(160315873,51626,116977952)
    keep=meta['keep']
    assert keep.sum()==1270184
    # Imported constants cannot take an exported proof back into the project.
    cross=G[~keep,:][:,keep]
    print('imported references to project',cross.nnz,flush=True)
    assert cross.nnz==0
    G.data[~keep[G.indices]]=0
    G.eliminate_zeros()
    G.sort_indices()
    print('project edges',G.nnz,flush=True)
    V=G.copy()
    V.data &= 2
    V.eliminate_zeros()
    print('project value edges',V.nnz,flush=True)
    return G,V,meta


def roots():
    return json.loads((R/'paths.json').read_text())['roots']


def inputs():
    notes=defaultdict(list)
    for row in read('after36'):
        if row['kernel'] and not row['labels']:
            notes[int(row['kernel'])].append(row)
    assert len(notes)==218 and sum(map(len,notes.values()))==224
    ends=defaultdict(set)
    for row in read('statement-anchors'):
        if row['id'] in LABELS and row['kernel'].isdigit():
            ends[row['id']].add(int(row['kernel']))
    for row in read('bridges27-priority'):
        assert row['label'] in LABELS
        ends[row['label']].add(int(row['id']))
    return notes,ends


def routes(G,V,m,notes,ends,out):
    ids=np.array(sorted(notes),dtype=np.int32)
    named={v:k for k,v in enumerate(sorted(set.union(*ends.values())))}
    extra={int(r['caller']) for r in read('g31-entries')}|{177043}
    assert len(extra)==7 and extra&named.keys()=={144628,142831}
    assert len(named)==39 and np.all(m['keep'][list(named)])
    keys=roots()
    assert len(set(notes)&named.keys())==0
    route_rows=[]
    coverage=defaultdict(lambda:defaultdict(set))
    skips={}
    nearest={}
    allmask=np.zeros_like(m['thm_mask'])
    smallest=np.full_like(m['depth'],len(m['depth']))
    for graph,role in [(G,'any'),(V,'value')]:
        cut=graph.copy()
        for j in named:
            cut.data[cut.indptr[j]:cut.indptr[j+1]]=0
        cut.eliminate_zeros()
        landmarks=sorted(named.keys()|extra)+[keys[n]['id'] for n in ROOTS]
        for j in landmarks:
            order,pred=breadth_first_order(graph,j,directed=True)
            if j not in named and j not in extra:
                bit=1<<landmarks[-5:].index(j)
                if role=='any':
                    allmask[order]|=bit
                    d=np.full(len(pred),-1,dtype=np.int32)
                    d[j]=0
                    for v in order[1:]:
                        d[v]=d[pred[v]]+1
                    smallest[order]=np.minimum(smallest[order],d[order])
                alt=breadth_first_order(cut,j,directed=True,return_predecessors=False)
                skips[role,j]=set(np.intersect1d(ids,alt).tolist())
            for i in ids:
                if pred[i]<0:
                    continue
                i=int(i)
                path=[i]
                while path[-1]!=j:
                    path.append(int(pred[path[-1]]))
                flags=[int(G[b,a]) for a,b in zip(path,path[1:])]
                assert min(flags)>0 and (role!='value' or all(n&2 for n in flags))
                coverage[role][j].add(i)
                if j not in named and j not in extra:
                    tagged='export'
                    choice=(len(flags),path[1],j)
                    nearest[role,i]=min(choice,nearest.get((role,i),choice))
                else:
                    tagged=' '.join(k for k in LABELS if j in ends[k]) or 'G31-calls'
                route_rows.append([role,tagged,j,i,len(flags),' '.join(map(str,path)),' '.join(map(str,flags))])
    assert np.array_equal(allmask[m['keep']],m['thm_mask'][m['keep']])
    reached=m['keep'] & (allmask>0)
    assert np.array_equal(smallest[reached],m['depth'][reached])
    save(out,'paths37','search labels end supplier depth path flags',route_rows)
    for i in ids:
        assert nearest['any',i][0]==m['depth'][i]
    print('Paths',len(route_rows))
    summary=[]
    result={}
    for role in ['any','value']:
        h=coverage[role]
        for lab,tests in list(ends.items())+[('union',set(named)),('except J09',set.union(*(v for k,v in ends.items() if k!='J09'))),('G31-calls',extra),('linkCore',{173836}),('linkGLOBAL7_items',{177043})]:
            hit=set.union(*(h[k] for k in tests))
            print(role,lab,len(tests),len(hit),len(set.intersection(*(h[k] for k in tests))))
            summary.append([role,lab,len(tests),sum(len(h[k]) for k in tests),len(hit),
                       len(set.intersection(*(h[k] for k in tests))),' '.join(map(str,sorted(hit)))])
        for k in keys:
            j=keys[k]['id']
            assert skips[role,j]<=h[j]
            print(role,k,len(h[j]),len(skips[role,j]))
        for i in ids:
            labs=' '.join(label for label in LABELS if any(i in h[v] for v in ends[label]))
            mask=sum(1<<idx for idx,k in enumerate(ROOTS) if i in h[keys[k]['id']])
            bypass=sum(1<<idx for idx,k in enumerate(ROOTS) if i in skips[role,keys[k]['id']])
            other=' '.join(str(j) for j in sorted(extra) if i in h[j])
            result[role,int(i)]=(mask,bypass,labs,other,nearest.get((role,i),('',None,None))[1])
    assert all(result['any',i][:2]==(31,0) for i in ids)
    save(out,'reach37','search label endpoints routes any_endpoint every_endpoint suppliers',summary)
    return result


def sensitivity(V,notes,ends,out):
    # Only specified edges change. This traces recorded routes, not logical equivalence.
    A10={i for i,items in notes.items() if any(t['item']=='A-10' for t in items)}
    assert len(A10)==8
    trial=[]
    tail=[173559,173560,173561,173562,177043]
    branches=[[173553,173554,173555,173556,*tail],[173553,173557,173558,*tail]]
    for branch in branches:
        assert all(V[c,p] for p,c in zip(branch,branch[1:]))
    for label,changes in [('both',[]),('only first',[(173559,173558)]),
                          ('only second',[(173559,173556)]),('neither',[(173559,173556),(173559,173558)]),
                          ('remove frame',[(177043,173562)]),('remove core',[(177043,173836)])]:
        g=V.copy()
        for c,p in changes:
            assert g[c,p]
            g[c,p]=0
        g.eliminate_zeros()
        order,pre=breadth_first_order(g,177043,directed=True)
        retained=sorted(i for i in notes if pre[i]>=0)
        selected=sorted(A10&set(retained))
        path=[]
        if pre[173553]>=0:
            path=[173553]
            while path[-1]!=177043:
                path.append(int(pre[path[-1]]))
        trial.append([label,len(retained),len(selected),' '.join(map(str,retained)),' '.join(map(str,path))])
        print('Branch',label,len(retained),selected,path)
    assert trial[0][1:4]==trial[1][1:4]
    assert set(trial[1][3].split())-set(trial[2][3].split())=={"173442"}
    assert [r[2] for r in trial]==[8,8,7,2,0,8]
    save(out,'projection37','retain additional frame ids route_from_173553',trial)
    axes=sorted(set.union(*ends.values()))
    tests=[]
    for label,disable in [('J09 last',{1484701}),('other 38',set(axes)-{1484701}),
                          ('outside J09',set.union(*(v for k,v in ends.items() if k!='J09')))]:
        g=V.copy()
        for i in disable:
            g.data[g.indptr[i]:g.indptr[i+1]]=0
        g.eliminate_zeros()
        for k,entry in roots().items():
            order=breadth_first_order(g,entry['id'],directed=True,return_predecessors=False)
            found=np.intersect1d(list(notes),order)
            tests.append([label,len(disable),k,len(found),' '.join(map(str,found))])
    print('Survivors',Counter((z[0],z[3]) for z in tests))
    with (out/'reach37.csv').open(newline='') as stream:
        row={r['label']:set(map(int,r['suppliers'].split())) for r in csv.DictReader(stream)
             if r['search']=='value'}
    union,through=row['union'],row['except J09']
    bypass=[set(map(int,t[-1].split())) for t in tests if t[0]=='outside J09']
    assert all(z==bypass[0] for z in bypass) and all(t[3]==0 for t in tests if t[0]!='outside J09')
    avoid=bypass[0]
    assert through|avoid==union
    groups={'forced':through-avoid,'both':through&avoid,'bypass only':avoid-through,'no value route':notes.keys()-union}
    assert list(map(len,groups.values()))==[71,63,81,3]
    save(out,'partition37','group count ids',[[k,len(v),' '.join(map(str,sorted(v)))] for k,v in groups.items()])
    save(out,'bypass37','remove endpoints root survivors ids',tests)


def placements(db,lean,out,notes,reach):
    direct=defaultdict(dict)
    for p,c,f in db.execute("""select dst_id,src_id,
               sum(case via when 'value' then 2 when 'type' then 1 else 8 end)
               from e where dst_id in (select unnest(?)) group by dst_id,src_id order by 1,2""",
               [sorted(notes)]).fetchall():
        assert f in (1,2,3)
        direct[p][c]=f
    assert set(direct)==notes.keys()
    with (out/'paths37.csv').open(newline='') as f:
        routes=list(csv.DictReader(f))
    focus={int(i) for a in routes if int(a['end']) in (142831,173836,177043,1359914,1359915) for i in a['path'].split()}
    allids={int(i) for a in routes for i in a['path'].split()} | set.union(*(set(d) for d in direct.values()))
    relays={}
    for i,j in db.execute("""select src_id,dst_id from e join k on src_id=k.id
            where via='value' and origin='project' and kind='theorem' and aux_rule='self' and value_tree=1""").fetchall():
        assert i not in relays
        relays[i]=j
    assert len(relays)==43131
    for i in sorted(notes):
        if i in relays:
            allids.add(relays[i])
    info={}
    hashes={}
    files={}
    for i,n,d,kind,rule,path,a,b,mask in db.execute("""select id,name,decl,kind,aux_rule,file,start_line,end_line,thm_mask
                         from k where id in (select unnest(?)) order by id""",[sorted(allids)]).fetchall():
        assert path and path.startswith('src/') and '..' not in Path(path).parts,(i,n)
        if path not in files:
            files[path]=(lean/path).read_bytes().split(b'\n')
        data=files[path]
        assert 1<=a<=b<=len(data)-int(not data[-1]) and b'\n'.join(data[a-1:b]).strip()
        url=BASE+quote(path,safe='/')+f'#L{a}-L{b}'
        hashes[i]=sha256(b'\n'.join(data[a-1:b])).hexdigest()
        info[i]=(n,d,kind,rule,mask,url)
    assert info.keys()==allids
    fields='kernel name declaration kind attribution mask url sha256'
    sites=[[i,*info[i],hashes[i]] for i in sorted(info)]
    save(out,'sites37',fields,sites)
    save(out,'focus37',fields,[row for row in sites if row[0] in focus])
    pairs=[]
    table=[]
    unique=set()
    for i in sorted(notes):
        rows=notes[i]
        n,d,kind,rule,mask,url=info[i]
        assert rule=='self' and mask==31 and all(t['claimed']==n for t in rows)
        cts=Counter(direct[i].values())
        for j,f in direct[i].items():
            assert info[j][4]==31
            pairs.append([i,j,f,int(relays.get(j)==i),info[j][3]])
            unique.add(j)
        am,ab,al,ac,au=reach['any',i]
        vm,vb,vl,vc,vu=reach['value',i]
        assert am==31 and ab==vb==0
        use=vu or au
        assert use in direct[i] and (not vu or direct[i][use]&2),(i,use)
        table.append([i,' '.join(t['item'] for t in rows),kind,n,url,relays.get(i,''),
                 len(direct[i]),cts[1],cts[2],cts[3],sum(relays.get(j)==i for j in direct[i]),am,vm,
                 al,vl,ac,vc,au,vu,use,direct[i][use],info[use][-1]])
    print('Modes',Counter(row[2] for row in pairs),'distinct users',len(unique),
          'forwarding edges',sum(r[3] for r in pairs),'supplier relays',len(notes.keys()&relays.keys()))
    print('Nonvalue',[(i,info[i][0]) for i in notes if not reach['value',i][0]])
    print('Focus',len(focus),'sites',len(sites))
    assert len(pairs)==10136 and len(unique)==9489 and sum(r[3] for r in pairs)==40
    save(out,'direct37','supplier user flags forwarding attribution',pairs)
    save(out,'owners37','kernel items kind name target forwards users only_type only_value both forwarding_users '
         'mask value_mask labels value_labels frame_sites frame_sites_value any_next value_next selected flags consumer',table)
    index=[]
    for key in ['paths37','sites37','direct37']:
        data=(out/(key+'.csv')).read_bytes()
        index.append([key+'.csv',data.count(b'\n')-1,sha256(data).hexdigest()])
    save(out,'index37','file rows sha256',index)


def run(work,lean,out):
    out.mkdir(exist_ok=True,parents=True)
    db=connection(work)
    notes,ends=inputs()
    G,V,m=graphs(db)
    reach=routes(G,V,m,notes,ends,out)
    sensitivity(V,notes,ends,out)
    placements(db,lean,out,notes,reach)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:4]))
