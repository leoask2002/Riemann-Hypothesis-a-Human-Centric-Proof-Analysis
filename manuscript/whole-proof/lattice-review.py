"""Keep structural access, explicit source roles and old ambiguous owners separate."""
from pathlib import Path
from hashlib import sha256
import sys,json
from paths import connection
from entrances import ROOT
from connections import write

READ={
 935533:(935536,63,"nT_bound","replace n by twice nT times the eighth-power loss","also used by T4 at line 98"),
 935534:(935564,527,"SZ.T1","absorb nT aE using the lower m bound","upper estimate only"),
 935535:(935564,528,"SZ.T2","absorb the m squared over k term using k at least xm","does not require cancelling the second density"),
 935536:(935564,529,"SZ.T3","use the upper m bound and the first density loss","dominant scalar power in the relaxed class"),
 935537:(935564,530,"SZ.T4","use nT2 at most n before scalar division","the exact density cancels if retained instead"),
 936334:(935564,507,"GrowthSizeBound","specify the quantified conclusion proved here","type reference only"),
 935564:(519427,441,"proposition_size_bound","apply the scalar estimate to GmA minus SigA","still requires control of SigA")
}


def run(inputs,base,prev,last,out,src):
    db=connection(inputs)
    for file,tag in [(base/"declarations","x"),(prev/"successors","w"),(last/"credits","pr"),
                     (last/"queue","q"),(out/"entrances","z"),(last/"pending-access","pa")]:
        db.read_parquet(str(file)+".parquet").create_view(tag)
    db.read_csv(str(last/"access.csv"),header=True).create_view("cuts")
    db.read_parquet(str(out/"all-cuts.parquet")).create_view("allcuts")
    db.read_csv(str(last/"crosswalk.csv"),header=True).create_view("cw")
    def one(sql):
        return db.sql(sql).fetchone()
    def save(sql,file):
        db.sql(sql).write_csv(str(out/file),header=True)
    assert one("""select count(*),countif(phase is null),countif(exclusive),countif(lost_mask>0 and not exclusive)
               from z""")== (776886,272267,425087,2)
    assert one("""select count(*) from w join z using(producer,consumer)
               where z.direct=w.direct and z.direct>0""")== (776886,)
    assert one("""select count(*) from z join pr using(producer,consumer)
               where z.phase=pr.phase""")== (504619,)
    save("""select producer,consumer,p.name as target,c.name as caller,z.p_mask,z.c_mask,z.lost_mask,
         z.other_consumer,z.other_input,z.other_mask,z.phase from z join x p on z.producer=p.declaration_id
         join x c on z.consumer=c.declaration_id where lost_mask>0 and not exclusive order by 1""","partial.csv")
    assert one("""select count(*),countif(exclusive),countif(p_origin='project' and exclusive),
           countif(p_origin='project' and not exclusive) from allcuts""")== (835777,835762,739357,11)
    db.execute("""create table more as select t.*,w.consumer old_next,w.evidence,w.direct,pr.phase,
         pn.name p_name,cn.name c_name,pn.min_distance pd,cn.min_distance cd,pn.file pf,pn.start_line pl,
         pn.end_line pe,cn.file cf,cn.start_line cl,cn.end_line ce
         from allcuts t left join w on w.producer=t.producer
         join x pn on pn.declaration_id=t.producer join x cn on cn.declaration_id=t.consumer
         left join pr on pr.producer=t.producer and pr.consumer=t.consumer
         where t.consumer is distinct from w.consumer""")
    assert one("""select count(*),count(distinct producer) filter (where exclusive),countif(exclusive and phase is null),
           countif(exclusive and evidence='shared_only'),countif(exclusive and evidence='unresolved'),
           countif(exclusive and evidence='generated'),countif(exclusive and pd=cd+1),
           max(cd-pd) from more""")== (1042,1038,1038,1002,33,3,64,14)
    save("from more order by producer,consumer","other-names.csv")
    save("""select producer,consumer,p,c,flags,lost_mask,p_mask,old_next,evidence,pd,cd,phase from more
            order by producer,consumer""","other-ids.csv")
    save("""select t.p,t.c,t.p_mask,t.lost_mask,t.p_origin,t.c_origin,a.name pname,b.name cname,t.flags
            from allcuts t join k a on a.id=t.p join k b on b.id=t.c where not exclusive order by 1,2""",
            "all-partial.csv")
    db.execute("""create temp view ja as select cw.junction,cw.forward,cw.backward,cw.kernel,cw.next_kernel,
        cw.declaration_id,cw.next_id,z.direct,z.entries_union,z.exclusive,z.lost_mask,z.other_consumer,z.other_input
        from cw left join z on z.p=cw.kernel and z.c=cw.next_kernel""")
    assert one("""select count(*),count(distinct junction),count(distinct kernel),count(direct),countif(exclusive),
          count(distinct kernel) filter(where exclusive),count(next_kernel),countif(lost_mask<>0 and not exclusive)
          from ja""")== (109,34,79,108,97,68,108,0)
    save("from ja order by junction,kernel","junction-entrances.csv")
    save("""select junction,count(*) positions,count(direct) direct_links,countif(exclusive) sole,
         countif(not exclusive) alternatives,count(*)-count(direct) roots from ja group by 1 order by 1""",
         "junction-summary.csv")
    assert one("""select count(*) from allcuts where (p,c) in
         ((144555,144601),(144593,144601),(144600,144601),(144601,144628),(144628,144629))
         and flags=2 and lost_mask=31 and exclusive""")== (5,)
    save("""select p,c,flags,lost_mask,producer,consumer,x.name pname,x.file pf,x.start_line pl,
         x.end_line pe,y.name cname,y.file cf,y.start_line cl,y.end_line ce from allcuts t
         join x on x.main_id=p join x y on y.main_id=c where (p,c) in
         ((144555,144601),(144593,144601),(144600,144601),(144601,144628),(144628,144629))
         order by p""","g31-calls.csv")
    small=set(t[0] for t in db.sql("""select declaration_id from pa join q using(declaration_id)
                 where host_scope='pending' and lost_union & (select bit::ubigint from cuts
                 where export='union' and test='J20.F')<>0""").fetchall())
    assert small==set(READ)-{935564}
    records=[]
    for i,(j,ln,token,role,limit) in READ.items():
        name,pf,a,b,user,cf,u,v,d,old,scope,exc=one(f"""select p.name,p.file,p.start_line,p.end_line,
        c.name,c.file,c.start_line,c.end_line,z.direct,z.phase,q.host_scope,z.exclusive
        from z join x p on p.declaration_id=z.producer join x c on c.declaration_id=z.consumer
        left join q on q.declaration_id=z.producer where producer={i} and consumer={j}""")
        data=(src/pf).read_bytes()
        text=(src/cf).read_bytes()
        assert u<=ln<=v and token in text.decode().split("\n")[ln-1] and old
        records.append(dict(producer=i,consumer=j,target=name,source=ROOT+pf+f"#L{a}-L{b}",
            target_sha256=sha256(data).hexdigest(),caller=user,application=ROOT+cf+f"#L{u}-L{v}",
            application_sha256=sha256(text).hexdigest(),pinpoint=ln,role=role,limit=limit,
            flags=d,sole=exc,prior_pair=old,prior_declaration=scope or "outside queue"))
    write(out/"terminal-uses.csv",records)
    db.execute("""create table allpairs as select * from pr union all select producer,consumer,
        'only entrance' from z where exclusive and phase is null""")
    assert one("select count(*),count(distinct (producer,consumer)) from allpairs")== (616319,616319)
    db.sql("from allpairs order by producer,consumer").write_parquet(str(out/"credits.parquet"),compression="zstd")
    db.execute("""create table queue as select q.*,case when q.host_scope<>'pending' then q.host_scope
            when declaration_id in """+str(tuple(READ))+""" then 'terminal role'
            when z.exclusive then 'only entrance'
            when q.declaration_id in (select producer from more where exclusive) then 'other sole consumer'
            else 'pending' end lattice_scope
            from q left join z on q.declaration_id=z.producer""")
    db.sql("from queue order by declaration_id").write_parquet(str(out/"queue.parquet"),compression="zstd")
    scopes=dict(db.sql("select lattice_scope,count(*) from queue group by 1 order by 1").fetchall())
    assert sum(scopes.values())==761638 and scopes["terminal role"]==6
    assert scopes["other sole consumer"]==1037 and scopes["pending"]==358314
    # Retain all old nodes with no named match. Follow the old shortest
    # successor forest to the last such node and check each boundary again.
    db.execute("""create table u as select x.*,w.consumer,w.shared,w.evidence,c.main_id c,c.name user_name,c.decl user_decl
           from x join w on w.producer=x.declaration_id join x c on c.declaration_id=w.consumer
           where x.main_id is null and x.min_distance=c.min_distance+1;
           create table st as from u where c is not null;
           create table tr as with recursive r as (select declaration_id,declaration_id topid,0 dist from st
              union all select u.declaration_id,r.topid,dist+1 from r join u on u.consumer=r.declaration_id)
           select r.*,s.consumer top_consumer,s.comparison top_kind,s.evidence top_evidence,s.shared top_shared
           from r join st s on r.topid=s.declaration_id""")
    assert one("select count(*),count(distinct declaration_id),count(distinct topid),max(dist) from tr")== (2180,2180,901,9)
    assert one("""select count(*),countif(evidence='shared_only'),countif(comparison='no_same_file_name')
           from st""")== (901,823,48)
    assert one("""select count(*),countif(top_shared>0),countif(top_kind='no_same_file_name')
           from tr join queue using(declaration_id) where lattice_scope='pending'""")[0]==2177
    db.sql("""select t.*,u.name,u.file,u.line,u.comparison,u.user_name,u.consumer,u.evidence,u.export_mask,
         q.lattice_scope from tr t join u using(declaration_id) left join queue q using(declaration_id)
         order by 1""").write_parquet(str(out/"unowned.parquet"),compression="zstd")
    save("""select declaration_id,consumer,topid,top_consumer,dist,comparison,top_kind,top_shared,export_mask
             from tr join u using(declaration_id) order by 1""","exits.csv")
    db.execute("""create temp table nk as select k.id,k.name,k.decl,k.file,k.start_line,k.end_line,k.module,k.aux_rule,
        k.shared_aux,case when starts_with(k.name,'_private.'||k.module||'.0.')
        then substr(k.name,length('_private.'||k.module||'.0.')+1) else k.name end sname
        from k where k.origin='project';
        create temp table miss as select u.declaration_id,u.file,u.line,u.name,nk.id alt,nk.file other_file,
          nk.start_line,nk.end_line,nk.name other_name,nk.aux_rule from u left join nk on u.name=nk.sname
          where u.comparison='no_same_file_name'""")
    assert one("select count(*),count(distinct declaration_id),count(alt) from miss")== (69,69,55)
    save("from miss order by declaration_id","name-hits.csv")
    db.execute("""create table refs as select distinct st.declaration_id producer,st.consumer,st.shared,
        a.id p,b.id c,a.shared_aux sp,b.shared_aux sc,e.via
        from st join nk a on a.decl=st.decl join e on e.dst_id=a.id join nk b on b.id=e.src_id
        and b.decl=st.user_decl where e.via in ('value','type')""")
    assert one("""select count(*),countif(h=shared),countif(s) from
           (select producer,shared,bit_or(if(via='type',1,2)) h,bool_and(sp or sc) s from refs group by all)""")== (823,823,823)
    save("from refs order by producer,p,c,via","boundary-refs.csv")
    assert one("""select count(distinct a.name),min(a.name) from e join nk a on a.id=e.dst_id
             where e.src_id=831100""")== (1,"GlobalTheory.SmGL.stdSum")
    outdata=dict(previous=738519,scopes=scopes,pending=scopes["pending"],structural_new=738519-scopes["pending"],
        pairs=616319,pairs_new=111029,pairs_pending=8197645-616319,
        other_sole_consumers=1038,new_declarations_other=1037,
        prior_successors=806998,successors_without_direct=806998-776886,
        uncredited_named=one("select count(*) from z where phase is null and not exclusive")[0],
        both_flags_removed=True,missing=2180,missing_pending=2177,exits=901,
        boundary_refs=one("select count(*) from refs")[0],
        exit_classes=db.sql("""select top_kind,top_evidence,count(distinct topid),count(*),max(dist)
                         from tr group by all order by 1,2""").fetchall())
    (out/"lattice-review.json").write_text(json.dumps(outdata,indent=2)+"\n")
    print(outdata)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
