"""Two synthetic countermodels for the sufficiency of the public graph summaries."""
from pathlib import Path
import numpy as np,pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order
import duckdb,sys,hashlib,json
HERE=Path(__file__).resolve().parent
N=1063440
ROOTS=np.arange(1022210,1022215,dtype='i4')
def run(base,out,route=None,stress=None):
    if not __debug__:raise ValueError("Enable assertions")
    db=duckdb.connect()
    db.sql("set threads=4;set memory_limit='3GB'")
    db.read_parquet(str(base/"declarations.parquet")).create_view("x")
    db.read_parquet(str(out/"env-tests.parquet")).create_view("t")
    db.read_csv(str(HERE.parents[1]/"reconstruction-v2/rh-methods.csv"),header=True).create_view("cards")
    db.read_csv(str(HERE.parents[1]/"backwards-audit/explicit-pairs.csv"),header=True).create_view("explicit_table")
    def cols(s):return tuple(db.sql(s).fetchnumpy().values())
    ids,mask,dist,parent,body,cut=cols("""select declaration_id::int,export_mask,min_distance,nearest_next_consumer,
             via_body_only,survives_56_pair_cut from x where declaration_id is not null order by 1""")
    def inflate(x,init=0):
        a=np.full(N,init,'i4')
        a[ids]=x
        return a
    key=lambda c,p:c.astype('i8')*N+p
    ac,ap=cols("select distinct consumer_id::int,prerequisite_id::int from cards")
    ec,ep,ef=cols("select consumer::int,producer::int,kind_mask::int from explicit_table")
    if route is not None:
        db.read_csv(str(route/"route-typed.csv"),header=True).create_view("hops")
        out=route
        ec,ep,ef=cols("""select consumer::int,producer::int,kind_mask::int from explicit_table
             union select consumer::int,producer::int,flag::int from hops""")
        assert len(ec)==2983
        endpoint={(int(a.producer),int(a.consumer)) for a in pd.read_csv(
            HERE.parent/"v2/checks/endpoint-edges.tsv",sep="\t").itertuples()}
    c,p,f,added=cols("""with g as (select consumer c,producer p,coalesce(explicit,f) flags,false added from t
         where not (bad_mask or bad_distance or bad_tie or bad_cut)
         union all select nearest_next_consumer,declaration_id,
           if(y.via_body_only=1 and a.via_body_only=0,1,2),true from
           (select * from x where nearest_next_consumer>=0) a
           join (select declaration_id b,via_body_only from x) y on nearest_next_consumer=y.b
           anti join t on t.producer=a.declaration_id and t.consumer=a.nearest_next_consumer)
           select c::int,p::int,flags::utinyint,added from g order by 1,2""")
    pairs=key(c,p)
    assert np.all(np.diff(pairs)>0) and len(c)==8197671 and added.sum()==20
    needed=np.zeros(len(pairs),bool)
    def locate(cs,ps):
        z=key(cs,ps)
        where=np.searchsorted(pairs,z)
        assert np.array_equal(pairs[where],z)
        return where
    explicit=locate(ec,ep)
    needed[explicit]=True
    extra=0
    if route is not None:
        wrong=f[explicit]!=ef
        extra=int(wrong.sum())
        assert extra==21 and np.all(f[explicit[wrong]]==3) and np.all(ef[wrong]==2)
        f[explicit]=ef
    assert np.array_equal(f[explicit],ef)
    intact=np.ones(len(pairs),bool)
    intact[locate(ac,ap)]=False
    def matrix(c,p,super_root=False):
        if super_root:
            c=np.r_[c,np.full(5,N,'i4')]
            p=np.r_[p,ROOTS]
        n=N+int(super_root)
        # Caller has sorted by consumer then prerequisite.
        offsets=np.r_[0,np.cumsum(np.bincount(c,minlength=n),dtype='i4')]
        return csr_matrix((np.ones(len(c),'u1'),p,offsets),shape=(n,n))
    def check(ff,record,initial=False,sorted_again=False):
        active=ff>0
        ag=matrix(c[active],p[active],True)
        def visit(g,root):
            seq,pr=breadth_first_order(g,root,directed=True)
            edges=seq[1:]
            if record:
                members=edges[pr[edges]!=N]
                needed[locate(pr[members],members)]=True
            return seq[seq!=N],pr
        order,pr=visit(ag,N)
        got=np.zeros(N,'i4')
        for j,r in enumerate(ROOTS):
            seq,_=visit(ag,r)
            got[seq]|=1<<j
        assert np.array_equal(got,inflate(mask))
        if sorted_again:
            live=key(c[active],p[active])
            which=np.searchsorted(live,key(ec,ep))
            assert np.array_equal(live[which],key(ec,ep)) and np.array_equal(ff[active][which],ef)
        else:
            assert np.array_equal(ff[explicit],ef)
        if route is not None:
            boundary=(c==1063436)
            assert set(zip(p[boundary & active].tolist(),ff[boundary & active].tolist()))=={(514599,1),(514633,2)}
            keep=active & ~(boundary & (p==514633))
            for value,sizes,total in [(False,[6,7,5,15,8],41),(True,[6,6,2,12,6],31)]:
                index=keep & ((ff&2!=0) if value else True)
                reduced=matrix(c[index],p[index])
                reached=set()
                for r,size in zip(ROOTS,sizes):
                    q=[int(r)]
                    seen={int(r)}
                    for h in q:
                        for u in reduced.indices[reduced.indptr[h]:reduced.indptr[h+1]]:
                            reached.add((int(u),h))
                            if u not in seen:
                                seen.add(int(u))
                                q.append(int(u))
                    assert len(seen)==size
                assert len(reached)==total
                if not value:
                    assert reached==endpoint
                del reduced
        assert np.array_equal(pr[ids[parent>=0]],parent[parent>=0])
        assert np.array_equal(pr[ROOTS],np.full(5,N))
        assert np.all(inflate(dist)[pr[order[5:]]]+1==inflate(dist)[order[5:]])
        del ag
        for take,expected,label in [(ff&2!=0,body,"body"),(intact & active,cut,"cut")]:
            seq,_=visit(matrix(c[take],p[take],True),N)
            found=np.zeros(N,'i4')
            found[seq]=1
            delta=np.where(found!=inflate(expected))[0]
            if label=="body" and initial:
                assert len(delta)==24 and np.all(found[delta]==0)
                missing.extend(delta.tolist())
            else:
                assert len(delta)==0
    missing=[]
    check(f,True,True)
    assert np.array_equal(np.bincount(f),[0,638608,3832758+extra,3726305-extra])
    assert np.all(needed[added])
    # Only new body edges with a producer already in the archived body cone.
    eligible=(f==1)&(inflate(body)[p]==1)
    eligible[explicit]=False
    # A path back into the body cone needs a new entry at one of the 24 nodes.
    # Convert only type-only incoming edges to those nodes, then retain the BFS witnesses.
    trial=f.copy()
    trial[(np.isin(p,missing)) & eligible]=2
    prior=needed.copy()
    check(trial,True)
    use=(trial!=f)&needed
    print("required trials",use.sum(),(needed&~prior).sum(),flush=True)
    assert use.sum()==16
    swaps=np.flatnonzero(eligible & ~use)
    remove=np.flatnonzero((f==1) & ~needed & ~eligible)
    untag=np.flatnonzero(f==3)
    untag=untag[~np.isin(untag,explicit)]
    print("available",len(swaps),len(remove),len(untag),flush=True)
    ids_out=[]
    totals=[]
    models=[]
    for side in [1,-1]:
        ff=f.copy()
        ff[use]=2
        ff[remove[::side][:26]]=0
        ff[swaps[::side][:8800-use.sum()]]=2
        ff[untag[::side][:221464-extra]]=2
        assert np.array_equal(np.bincount(ff),[26,629782,4063022,3504841])
        check(ff,False)
        models.append(ff)
        totals.append(dict(removed=int((ff==0).sum()),relabeled=int(((ff!=f)&(ff>0)).sum()),
             sha256_c_p_flag=hashlib.sha256(np.stack([c,p,ff],axis=1).astype('<i4').tobytes()).hexdigest()))
    assert len(remove)>=52 and len(untag)>=16*221464
    diff=models[0]!=models[1]
    changed=(models[0]==0)|(models[1]==0)
    pd.DataFrame(dict(producer=p[changed],consumer=c[changed],proposed=f[changed],first=models[0][changed],
       second=models[1][changed])).to_csv(out/"synthetic-pair-differences.csv",index=False)
    data=dict(typed_candidate=[638608,3832737,3726309],typed_archived=[629782,4063022,3504841],
        missing_nearest=int(added.sum()),forbidden=3,wrong_explicit=4+extra,body_before=801877,body_missing=missing,
        type_promotions=int(use.sum()),removal_pool=len(remove),switch_pool=len(swaps),both_pool=len(untag),
        different_pairs=int(changed.sum()),different_flags_or_pairs=int(diff.sum()),models=totals)
    if stress is not None:
        data["switches"]=stress(db,out,c,p,models[0],needed,intact,inflate(dist),check)
    (out/"synthetic-checks.json").write_text(json.dumps(data,indent=2)+"\n")
    print(data)

if __name__=="__main__":run(*map(Path,sys.argv[1:]))
