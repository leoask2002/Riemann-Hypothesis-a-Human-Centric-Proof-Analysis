"""Compare manually supplied and generated Cpt declarations at the typed-reference level."""
from collections import defaultdict,Counter
from pathlib import Path
import sys,re,csv,duckdb,numpy as np,pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order

def run(lean,base,env,out):
    if not __debug__:raise ValueError("Enable assertions")
    db=duckdb.connect()
    db.sql("set memory_limit='4GB';set threads=4")
    for v,f in [('n','env-nodes'),('j','env-join'),('l','env-links')]:
        db.read_parquet(str(env/(f+'.parquet'))).create_view(v)
    db.read_parquet(str(base/'constants.parquet')).create_view('k')
    get=lambda s:db.sql(s).fetchall()
    directory=lean/'src/Formalism/HermitianCurvature/HermitianCurvatureProofs'
    lines=(directory/'CutCptCopy.lean').read_text().splitlines()
    names=lambda a,b:re.findall(r'\x60(Formalism[\w.]+)', '\n'.join(lines[a-1:b]))
    rep=names(16,19)
    special=dict(zip(rep[::2],rep[1::2]))
    manual=set(names(21,26))
    roots=names(28,30)
    assert (len(special),len(manual),len(roots))==(3,14,6)
    terminals=set(special)|manual
    # Calculate the intersection of the forward and reverse closures on the
    # full Formalism projection. Stop at a manual or special replacement.
    N=1590452
    mask=db.sql("select starts_with(name,'Formalism.') as u from n order by id").fetchnumpy()['u']
    ids={k:i for k,i in get("select name,id from n where name in ("+','.join("'"+t+"'" for t in sorted(terminals|set(roots)))+")")}
    seed=[ids[x] for x in sorted(terminals)]
    e=db.sql("select c,p,flags from l order by c,p").fetchnumpy()
    c,p=e['c'],e['p']
    off=np.r_[0,np.cumsum(np.bincount(c,minlength=N))]
    eligible=mask[p]&mask[c]&~np.isin(c,seed)
    g=csr_matrix((np.ones(eligible.sum(),'u1'),(c[eligible],p[eligible])),shape=(N,N))
    def closure(graph,vertices):
        bit=np.zeros(N,bool)
        for v in vertices:
            bit[breadth_first_order(graph,v,directed=True,return_predecessors=False)]=True
        return bit
    touch=closure(g.transpose().tocsr(),seed)
    root_masks=np.zeros(N,'u1')
    for i,v in enumerate(roots):
        root_masks[closure(g,[ids[v]])]|=1<<i
    a=np.flatnonzero(touch & (root_masks>0))
    db.register("trace",pd.DataFrame({'id':a,'roots':root_masks[a]}))
    rows=get("""select n.id,n.name,n.file,n.start_line,n.end_line,roots
                   from trace join n using(id) order by n.id""")
    mapped={k:special.get(k,k+'Cpt') for i,k,*_ in rows}
    mapped.update(special)
    mapped.update({x:x+'Cpt' for x in manual})
    db.register('translations',pd.DataFrame(list(mapped.items()),columns=['src','dst']))
    info=get("""select s.id,s.name,t.id,t.name,t.file,t.start_line,t.end_line,j.old_id,j.kernel_mask
        from translations tr join n s on s.name=src left join n t on t.name=dst left join j on j.id=t.id""")
    lut={a:(b,fn,lo,hi,d,km) for a,x,b,y,fn,lo,hi,d,km in info}
    assert all(b is not None for b,*r in lut.values())
    def links(v):
        return {int(p[i]):int(e['flags'][i]) for i in range(off[v],off[v+1])}
    def rename(v):return lut[v][0] if v in lut else v
    def translated(q):
        result={}
        for v,f in links(q).items():
            tgt=rename(v)
            result[tgt]=result.get(tgt,0)|f
        return result
    def classify(i):return 'manual' if i in manual else 'special' if i in special else 'affected'
    report=[]
    diff=[]
    for i,name,f,lo,hi,bits in rows:
        b,fn,l,h,oid,km=lut[i]
        left,right=translated(i),links(b)
        delta=sorted(set(left.items())^set(right.items()))
        for v,flag in delta:
            diff.append([i,b,v,flag,'expected' if (v,flag) in left.items() else 'observed'])
        report.append(dict(original=i,original_name=name,file=f,start=lo,end=hi,roots=bits,role=classify(name),
            translated=b,actual_name=mapped[name],consumer_file=fn,first=l,last=h,archive_id=oid,
            kernel_mask=km,projected=len(left),observed=len(right),symmetric_difference=len(delta)))
    with (out/'transfer-map.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=report[0],lineterminator='\n')
        w.writeheader()
        w.writerows(report)
    db.register('deltas',pd.DataFrame(diff,columns=['original','translated','id','flags','side']))
    db.sql('select * from deltas join n using(id) order by original,side,id').write_csv(str(out/'transfer-diff.csv'),header=True)
    # Compare all affected rows jointly. The first invariant is the list of
    # incident rows, preserving the two labels and all shared names.
    from math import factorial,prod
    def signature(side):
        sig=defaultdict(list)
        for i,b,v,flag,which in diff:
            if which==side and (i not in seed):sig[v].append((i,flag))
        return sig
    A,B=signature('expected'),signature('observed')

    assert get("""select count(*) from deltas d join n using(id) join
        (select id as original from trace) x using(original)
        where d.original not in ("""+",".join(map(str,seed))+") and (named or flags<>2)")==[(0,)]
    assert len(A)==len(B)==30 and set(A).isdisjoint(B)
    assert not any(set(links(v))&(set(A)|set(B)) for v in set(A)|set(B))
    pairs=[(i,lut[i][0]) for i in a if i not in seed]
    domain={v for i,b in pairs for v in translated(i)}
    image={v for i,b in pairs for v in links(b)}
    assert len(image)==len(domain)+1
    keep={(int(i),v) for i,b in pairs for v,f in translated(i).items()
          if links(b).get(v)==f and v in (set(A)|set(B))}
    assert keep=={(36479,1081967)}
    assert len(A[1081967])==3
    for layer in [False,True]:
        def groups(S):
            result=defaultdict(list)
            for v,refs in S.items():
                key=(tuple(sorted(refs)),tuple(sorted(links(v).items())) if layer else ())
                result[key].append(v)
            return result
        X,Z=groups(A),groups(B)
        assert X.keys()==Z.keys() and all(len(X[k])==len(Z[k]) for k in X)
        assert prod(factorial(len(x)) for x in X.values())==[41716824145920000,250822656000][layer]
    matching={v:w for k in X for v,w in zip(sorted(X[k]),sorted(Z[k]))}
    assert matching[1081967]==1081960
    assert all(links(v)==links(w) for v,w in matching.items())
    for i,b in pairs:
        expected={(matching[v] if v in matching and (i,v) not in keep else v):flag
                  for v,flag in translated(i).items()}
        assert expected==links(b)
    with (out/'transfer-matching.csv').open('w') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(['expected','observed','original_rows','row_flags','outgoing','class_size'])
        for key in sorted(X):
            for v in sorted(X[key]):
                wr.writerow([v,matching[v],' '.join(str(i) for i,flag in key[0]),
                    ' '.join(str(flag) for i,flag in key[0]),len(key[1]),len(X[key])])
    assert len(pairs)==56 and len(a)==70 and int((root_masks>0).sum())==21924
    assert sum(len(translated(i)) for i,b in pairs)==1191
    assert sum(translated(i)!=links(b) for i,b in pairs)==6
    assert sum(len(v) for v in A.values())==32 and sum(len(links(v)) for v in A)==64
    hit=sorted((r['archive_id'],r['observed']) for r in report if r['kernel_mask'] and not r['consumer_file'])
    assert hit==[(733313,52),(733320,2),(733323,2),(733329,6),(733333,11)]
    assert all(r['symmetric_difference']==0 for r in report if not r['consumer_file'])
    assert all(r['kernel_mask']==31 for r in report if r['archive_id'] in dict(hit))
    print('distinct inputs',len(domain),len(image))
    print('classes',sorted(len(x) for x in X.values()))
    print(int((root_masks>0).sum()),len(a),len(info))
    print(Counter((r['role'],r['symmetric_difference']==0,r['kernel_mask'] is not None) for r in report))
    print(get('select d.side,n.named,count(*),count(distinct id) from deltas d join n using(id) group by all order by 1,2'))

if __name__=='__main__':run(*map(Path,sys.argv[1:]))
