"""Relate two complete inventories without merging competing source locations."""
import duckdb,sys,re,json
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order
from paths import ROOTS
HERE=Path(__file__).resolve().parent

def run(base,cov,out):
    if not __debug__: raise ValueError("Enable assertions")
    db=duckdb.connect()
    db.sql("set threads=4;set memory_limit='5GB'")
    for v,p in [("k",base/"constants"),("x",base/"declarations"),("n",out/"env-nodes"),
                ("l",out/"env-links"),("raw",cov/"raw-pairs"),("a",cov/"checked")]:
        db.read_parquet(str(p)+".parquet").create_view(v)
    def one(s):return db.sql(s).fetchone()
    def dump(name,s):db.sql(s).write_parquet(str(out/(name+".parquet")),compression='zstd')
    def tocsv(name,s):db.sql(s).write_csv(str(out/(name+".csv")),header=True)
    assert one("select count(*),count(distinct name),countif(named),countif(in_cone) from n")==(
        1590452,1590452,1063284,804912)
    db.sql("""create table lookup as select k.id as rid,n.id,k.shared_aux,k.aux_rule,k.name,k.decl,
        k.thm_mask from k join n on n.name=if(k.shared_aux or k.decl is null,k.name,k.decl)
        where k.origin='project'""")
    assert one("select count(*),count(distinct rid),count(distinct id) from lookup")== (1270184,1270184,1196378)
    db.sql("""create table exacts as select id,bit_or(thm_mask) as kernel_mask,min(rid) as least_id
              from lookup group by id""")
    db.sql("""create table ptr as select i.id,j.id as parent from lookup i join n j on i.decl=j.name
               where i.shared_aux""")
    assert one("select count(*),count(distinct id) from ptr")== (391299,391299)
    # Alternative only for rows without a strict same-file match.
    db.sql("""create table arch as select x.declaration_id old_id,n.id,x.comparison,n.named,x.name,x.file,
        x.line,n.name env_name,n.file env_file,n.start_line,n.end_line,x.export_mask,x.min_distance,
        x.via_body_only,x.survives_56_pair_cut,x.nearest_next_consumer
        from x join n on n.name=case when x.decl is not null then x.decl
          when x.declaration_id=634381 then 'LateralTheory.E.StepKPf.ChasePf.rD_ι_assoc'
          else x.name end where x.declaration_id is not null""")
    assert one("select count(*),count(distinct old_id),count(distinct id) from arch")== (807003,807003,807003)
    assert one("""select count(*) from k join arch a on a.name=k.name where old_id=634381 and
        k.decl=a.env_name and k.aux_rule='nested' and k.start_line=9 and k.file='src/'||a.file""")== (1,)
    tocsv("environment-locations","""select old_id,name,file,line,id,env_name,env_file,start_line,end_line,
        named,kernel_mask from arch left join exacts using(id) where comparison='no_same_file_name' order by old_id""")
    # Test an alternative ownership convention. Only unobserved helper assignments use a spelling rule.
    # A prefix can attach a helper to an otherwise unreachable user. It cannot show that user was called.
    names={n:i for n,i in db.sql("select name,id from n where named").fetchall()}
    size=1590452
    fold=np.arange(size,dtype=np.int32)
    z=db.sql("from ptr").fetchnumpy()
    fold[z['id']]=z['parent']
    guessed=np.zeros(size,bool)
    private=re.compile(r'^_private\..+?\.0\.')
    shared=re.compile(r"^(_proof_\d+(_\d+)*|proof_\d+|_simp_\d+(_\d+)*|_abel_\d+(_\d+)*|_aux_\d+(_\d+)*|_?match_\d+(_\d+)*|_auxLemma|\d+)$")
    for i,s in db.sql("select id,name from n anti join exacts using(id) where not named").fetchall():
        for a in (s,private.sub('',s)):
            rest=a.split('.')
            while len(rest)>1:
                suffix=rest.pop()
                key='.'.join(rest)
                if key in names:
                    if shared.fullmatch(suffix):
                        fold[i]=names[key]
                        guessed[i]=True
                    break
            if guessed[i]:break
    del names
    m0=np.arange(size,dtype=np.int32)
    m1=np.where(guessed,m0,fold)
    reg=db.sql("select old_id,id from arch").fetchnumpy()
    order=m0+1063440
    order[reg['id']]=reg['old_id']
    rev=np.argsort(order).astype('i4')
    rank=np.argsort(rev).astype('i4')
    roots=np.array([one(f"select id from arch where old_id={1022210+i} and name='{r}'")[0] for i,r in enumerate(ROOTS)])
    db.read_csv(str(HERE.parents[1]/"reconstruction-v2/rh-methods.csv"),header=True).create_view("cards")
    card=db.sql("""select distinct c.id::int c,p.id::int p from cards join arch c on consumer_id=c.old_id
        join arch p on prerequisite_id=p.old_id""").fetchnumpy()
    code=lambda c,p:c.astype('i8')*size+p
    assert len(card["c"])==56
    drop=code(card["c"],card["p"])
    edges=db.sql("from l").fetchnumpy()
    def traverse(c,p,rt):
        g=csr_matrix((np.ones(len(c),dtype='u1'),(rank[c],rank[p])),shape=(size,size))
        g.sort_indices()
        def bfs(i):
            return breadth_first_order(g,rank[i],directed=True,return_predecessors=False)
        masks=np.zeros(size,'u1')
        for bit,t in enumerate(rt):
            masks[rev[bfs(t)]] |= 1<<bit
        return masks
    def near(c,p):
        # Deterministic multi-source BFS in old ID order on matched nodes, others ordered last.
        ii=np.lexsort((rank[p],rank[c]))
        v=rank[p[ii]]
        offs=np.r_[0,np.cumsum(np.bincount(rank[c],minlength=size))]
        dist=np.full(size,-1,'i4')
        successor=np.full(size,-1,'i4')
        front=rank[roots]
        dist[front]=0
        level=0
        while len(front):
            span=offs[front+1]-offs[front]
            a=np.repeat(offs[front]-np.cumsum(span)+span,span)+np.arange(sum(map(int,span)))
            candidates=v[a]
            unseen=np.where(dist[candidates]<0)[0]
            _,first=np.unique(candidates[unseen],return_index=True)
            keep=unseen[np.sort(first)]
            child=candidates[keep]
            successor[child]=rev[np.repeat(front,span)[keep]]
            level+=1
            dist[child]=level
            front=child
        return dist[rank],successor[rank]
    arrays={'id':m0,'parent':fold,'guess':guessed}
    totals={}
    for key,assign in [('separate',m0),('known',m1),('prefix',fold)]:
        c,p=assign[edges['c']],assign[edges['p']]
        masks=traverse(c,p,roots)
        dist,nxt=near(c,p)
        body=(edges["flags"]&2)!=0
        cut=~np.isin(code(c,p),drop,kind='sort')
        assert np.array_equal(dist>=0,masks>0)
        arrays.update({key:masks,key+'_distance':dist,key+'_next':nxt,
                       key+'_body':traverse(c[body],p[body],roots)>0,
                       key+'_cut':traverse(c[cut],p[cut],roots)>0})
        print(key,(masks>0).sum(),(masks[:1063284]>0).sum(),np.max(dist),flush=True)
    import pandas as pd
    db.register("samples",pd.DataFrame(arrays))
    dump("env-join","""select s.*,a.old_id,a.comparison,e.kernel_mask,e.least_id
          from samples s left join arch a using(id) left join exacts e using(id) order by id""")
    print("guessed",guessed.sum())
    for key in ['separate','known','prefix']:
        rows=one(f"""select countif({key}>0),countif({key}>0 and n.named),countif({key}>0 and old_id is null),
           countif({key}=0 and old_id is not null),countif({key}=export_mask),
           countif({key}_distance=min_distance),countif({key}_body=via_body_only),
           countif({key}_cut=survives_56_pair_cut),countif(b.sid=nearest_next_consumer),
           countif({key}=kernel_mask),countif({key}>0 and kernel_mask is null)
           from samples s join n using(id) left join arch a using(id)
           left join exacts e using(id) left join (select old_id as sid,id as bid from arch) b on s.{key}_next=b.bid""")
        totals[key]=dict(zip("reach named extra missing equal_mask equal_distance equal_body equal_cut same_successor equal_kernel extra_kernel".split(),rows))
    print(totals)
    (out/"environment-summary.json").write_text(json.dumps(totals,indent=2)+"\n")

if __name__=="__main__":run(*map(Path,sys.argv[1:]))
