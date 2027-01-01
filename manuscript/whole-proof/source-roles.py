"""Account for all remaining recorded successors. Keep proof links, shared inputs and exclusions distinct."""
from pathlib import Path
import csv,sys,re,json,hashlib
from collections import Counter,deque,defaultdict
from functools import lru_cache
import duckdb,numpy as np,pandas as pd

HERE=Path(__file__).resolve().parent
GEN={733313,733320,733323,733329,733333}
def run(lean,base,env,out):
    if not __debug__:raise ValueError('Use assertions')
    db=duckdb.connect()
    db.sql("set threads=4;set memory_limit='4GB'")
    for v,f in [('n','env-nodes'),('j','env-join'),('l','env-links'),('e','env-examples'),
                ('q','queue'),('credits','credits')]:
        db.read_parquet(str(env/(f+'.parquet'))).create_view(v)
    db.read_csv(str(env/'env-pending.csv'),header=True).create_view('wait')
    db.read_csv(str(out/'order-copies.csv'),header=True).create_view('copies')
    db.read_parquet(str(base/'declarations.parquet')).create_view('x')
    db.read_parquet(str(base/'constants.parquet')).create_view('k')
    def get(q):return db.sql(q).fetchall()
    def save(name,q):db.sql(q).write_parquet(str(out/(name+'.parquet')),compression='zstd')
    # Retain every reported archived location, alongside the file in the compiled inventory.
    db.sql("""create table loc as select j.old_id as d,n.id,n.name,n.file,n.start_line lo,n.end_line hi,
           x.file as oldfile,x.line,n.named,j.separate as reach,j.kernel_mask as kmask
           from j join n using(id) join x on x.declaration_id=j.old_id
           where j.old_id in (select producer from wait union select consumer from wait)""")
    assert get('select d from loc where not named order by 1')==[(i,) for i in sorted(GEN)]
    assert not get("""select d from loc where named and file<>oldfile and d not in (select old_id from copies)""")
    assert get('select count(*) from loc join k using(name) where not named and aux_rule=\'unranged\'')==[(5,)]
    loc={d:(i,name,f or of,lo or 945,hi or 945,of,line,reach,kmask)
           for d,i,name,f,lo,hi,of,line,named,reach,kmask in get('from loc')}
    @lru_cache(None)
    def read(f):
        data=(lean/'src'/f).read_bytes()
        return data.decode().splitlines(),hashlib.sha256(data).hexdigest()
    def hits(f,l,h,name):
        token=re.compile(r"(?<![\w'])"+re.escape(name.split('.')[-1])+r"(?![\w'])")
        lines=read(f)[0]
        return [i for i in range(l,h+1) if token.search(lines[i-1].split('--')[0])]
    # No ownership map is used on the paths. A projection node labelled as a
    # declaration is never an internal vertex. Check each step against env-links.
    edge=db.sql("select c,p,flags from l order by c,p").fetchnumpy()
    off=np.r_[0,np.cumsum(np.bincount(edge['c'],minlength=1590452))]
    indegree=np.bincount(edge['p'],minlength=1590452)
    assert get('select count(*) from n where named<>(id<1063284)')==[(0,)]
    @lru_cache(None)
    def paths(start):
        found={start:[]}
        todo=deque([start])
        while todo:
            u=todo.popleft()
            for i in range(off[u],off[u+1]):
                v=int(edge['p'][i])
                if v in found:continue
                found[v]=found[u]+[(v,int(edge['flags'][i]))]
                if v>=1063284:todo.append(v)
        return found
    examples=defaultdict(list)
    for a,b,p,c,flags,pn,cn in get("""select producer,consumer,e.p,e.c,e.flags,u.name,v.name from e
        join wait using(producer,consumer) join n u on u.id=e.p join n v on v.id=e.c"""):
        assert ((edge['p'][off[c]:off[c+1]]==p)&(edge['flags'][off[c]:off[c+1]]==flags)).any()
        examples[a,b].append((p,c,flags,pn,cn))
    rows=[]
    for a,b,prior,pending in get("select producer,consumer,assessment,pending from wait order by producer"):
        pi,pe,pf,ps,pt,pof,pl,pr,pk=loc[a]
        ci,ce,cf,cs,ct,cof,cl,cr,ck=loc[b]
        for d,f,s in ((a,pf,ps),(b,cf,cs)):
            if d in GEN:assert read(f)[0][s-1]=='cpt_copy_thms'
        P,C=paths(pi),paths(ci)
        E=examples[a,b]
        eligible=sorted((len(P[p])+len(C[c]),p,c,flags,pn,cn)
                      for p,c,flags,pn,cn in E if p in P and c in C)
        calls=[]
        wp=wc=[]
        p=c=flags=pn=cn=None
        if eligible:
            _,p,c,flags,pn,cn=eligible[0]
            wp=P[p]
            wc=C[c]
            role='shared input' if wp else ('mediated' if wc else 'direct')
        elif E:
            assert len(E)==1
            p,c,flags,pn,cn=E[0]
            assert p==pi and c not in C and indegree[c]==0
            assert re.fullmatch(re.escape(ce)+r'\._simp_\d+_\d+',cn)
            assert cf==cof
            calls=hits(cf,cs,ct,pe)
            assert calls and any('simp' in line for line in read(cf)[0][cs-1:ct])
            role='unreferenced simp helper'
        else:
            assert prior=='location' and cf!=cof
            lines=read(cof)[0]
            stop=next((i for i in range(cl,len(lines)) if re.match(
                r'^(?:@|theorem|def |lemma |example |noncomputable |end\b|instance |namespace |private |variable |section |open )',lines[i])),len(lines))
            calls=hits(cof,cl+1,stop,pe)
            assert calls and pi not in C
            role='other proof body'
        rows.append(dict(producer=a,consumer=b,pending=pending,prior=prior,role=role,
            input_id=pi,consumer_id=ci,input_name=pe,consumer_name=ce,source=pf,start=ps,end=pt,
            consumer_source=cf,cstart=cs,cend=ct,archive_source=pof,archive_line=pl,
            archive_consumer=cof,archive_consumer_line=cl,mentions=' '.join(map(str,calls)),
            input_arm=json.dumps(wp,separators=(',',':')),consumer_arm=json.dumps(wc,separators=(',',':')),
            p=p,c=c,flags=flags,p_name=pn,c_name=cn,alternatives=len(eligible),
            input_mask=pr,consumer_mask=cr,kernel_input=pk,kernel_consumer=ck,
            at_p=int(indegree[p]) if p is not None else None,at_c=int(indegree[c]) if c is not None else None))
    assert len(rows)==361
    def write(file,rows):
        with (out/file).open('w') as f:
            writer=csv.DictWriter(f,rows[0].keys(),lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
    write('source-roles.csv',rows)
    write('source-exclusions.csv',[r for r in rows if r['mentions']])
    files={r[k] for r in rows for k in ['source','consumer_source','archive_source','archive_consumer']}
    write('source-files.csv',[dict(file=f,sha256=read(f)[1]) for f in sorted(files)])
    db.read_csv(str(out/'source-roles.csv'),header=True).create_view('roles')
    save('queue',"""select q.*,coalesce(r.role,q.env_scope) as source_scope from q left join roles r
        on q.declaration_id=r.producer and r.pending order by q.declaration_id""")
    save('credits',"""select * from credits union all select producer,consumer,role from roles order by producer,consumer""")
    db.read_parquet(str(out/'queue.parquet')).create_view('updated')
    db.read_parquet(str(out/'credits.parquet')).create_view('result')
    assert get("select count(*),count(distinct declaration_id),countif(source_scope='pending') from updated")==[(761638,761638,0)]
    for v,f in [('r',base/'relays.csv'),('ep',HERE/'endpoints.csv'),('cm',HERE/'receipts/common.csv')]:
        db.read_csv(str(f),header=True).create_view(v)
    save('all-declarations',"""select x.declaration_id,case when r.consumer is not null then 'single constant'
        when ep.id is not null then 'endpoint' when cm.declaration_id is not null then 'bounded common'
        else u.source_scope end as source_scope from x
        left join (from r where match_kind='two_owners') r on x.declaration_id=r.consumer
        left join ep on x.declaration_id=ep.id left join cm on x.declaration_id=cm.declaration_id
        left join updated u on u.declaration_id=x.declaration_id
        where x.reverse_index_status='unassigned_semantic_review' order by 1""")
    db.read_parquet(str(out/'all-declarations.parquet')).create_view('totals')
    assert get("""select count(*),count(distinct declaration_id),count(source_scope),
                 countif(source_scope='single constant'),countif(source_scope='endpoint'),countif(source_scope='bounded common')
                 from totals""")==[(803528,803528,803528,41865,12,13)]
    assert get("select count(*),count(distinct(producer,consumer)) from result")==[(807670,807670)]
    print(get("""select role,count(*),countif(pending),countif(input_mask>0),countif(consumer_mask>0),
        countif(kernel_input>0),countif(kernel_consumer>0),countif(alternatives>1) from roles group by all order by 1"""))
    print(len(files), 'source files')

if __name__=='__main__':run(*map(Path,sys.argv[1:]))
