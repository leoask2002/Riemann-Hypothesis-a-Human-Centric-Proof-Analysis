"""Check the induced paths and advance only existing archived successor rows."""
from pathlib import Path
import json, sys, duckdb
HERE=Path(__file__).resolve().parent


def run(base,previous,out):
    if not __debug__: raise ValueError("Enable assertions")
    db=duckdb.connect()
    db.sql("set threads=4; set memory_limit='5GB'")
    for v,p in [("k",base/"constants"),("x",base/"declarations"),("q",previous/"queue"),
                ("pr",previous/"credits"),("a",out/"details"),("d",out/"degrees"),
                ("f",out/"full_paths"),("t",out/"proof_paths")]:
        db.read_parquet(str(p)+".parquet").create_view(v)
    for name,tag in [("cover-sites","addr"),("cover-routes","legs"),("full-walks","fw"),("proof-walks","tw")]:
        db.read_csv(str(out/(name+".csv")),header=True).create_view(tag)
    def one(sql):return db.sql(sql).fetchone()
    def rows(sql):
        ans=db.sql(sql)
        return [dict(zip(ans.columns,r)) for r in ans.fetchall()]
    def csv(name,sql): db.sql(sql).write_csv(str(out/(name+".csv")),header=True)
    def parquet(name,sql):db.sql(sql).write_parquet(str(out/(name+".parquet")),compression="zstd")
    assert one("select count(*),countif(length>0),max(length),max(expanded) from fw")== (804545,802239,39,39)
    assert one("select count(*),countif(length>0),max(length),max(expanded) from tw")== (633425,632076,39,39)
    assert one("select count(*),count(distinct producer),count(tops),countif(tops>0) from a")== (806998,806998,804521,802215)
    db.sql("""create table joined as select a.*,fw.length,fw.expanded,fw.visible_chain,fw.expanded_chain,
        tw.length proof_length,tw.expanded proof_expanded,tw.visible_chain proof_chain,
        case when u is null or v is null then 'missing'
             when u>v then 'order'
             when tops=0 then 'disconnected'
             when supplier_count>1 or user_count>1 then 'mutual'
             when dist=1 then 'named cover, direct'
             when dist>1 then 'named cover via helpers'
             when tops>1 then 'via several maximal inputs'
             else 'via one maximal input' end role14 from a
             left join fw using(v,u) left join tw using(v,u)""")
    assert one("""select count(*),countif((length is null)<>(tops is null)),
           countif((length=1)<>(dist>0)),countif((proof_length>0)<>(proof_tops>0)),
           countif((length>0)<>(tops>0)),countif(tops>0 and u>=v),countif(length>0 and phase is null),
           countif(length>0 and statement_scope='pending') from joined""")== (806998,0,0,0,0,0,184834,327356)
    db.sql("""create table assigned as from joined where length>0 and supplier_count=1 and user_count=1""")
    assert one("select count(*),countif(phase is null),countif(statement_scope='pending') from assigned")== (802213,184832,327354)
    db.sql("""create table credits as select * from pr union all select producer,consumer,role14
            from assigned where phase is null""")
    assert one("select count(*),count(distinct (producer,consumer)) from credits")== (802883,802883)
    db.sql("""create table queue as select q.*,case when q.statement_scope='pending' and c.producer is not null
             then c.role14 else q.statement_scope end cover_scope from q left join assigned c on c.producer=q.declaration_id""")
    assert one("select count(*),countif(cover_scope='pending') from queue")== (761638,4527)
    assert one("""select count(*),countif(j.role14='missing'),countif(j.role14='order'),
          countif(j.role14='disconnected'),countif(j.role14='mutual') from queue q join joined j
          on j.producer=q.declaration_id where q.cover_scope='pending'""")== (4527,2441,1219,865,2)
    for reason in ["missing","order","disconnected","mutual"]:
        csv("open-"+reason,f"""select producer,consumer,p,c,evidence from joined
               where statement_scope='pending' and role14='{reason}' order by producer""")
    csv("cover-reasons","""select role14,evidence,count(*) n,countif(phase is null) unassigned_pair,
        countif(statement_scope='pending') unassigned_declaration,countif(proof_length>0) theorem_path
        from joined group by all order by 1,2""")
    parquet("checked","from joined order by producer")
    parquet("queue","from queue order by declaration_id")
    parquet("credits","from credits order by producer,consumer")
    cond="id in ('G08','G13','G14','G17','G31','J09','J12','J14','J16','J18','J20')"
    db.sql(f"""create table focus as select b,kernel,string_agg(distinct id,' ' order by id) labels from addr
           where {cond} group by b,kernel""")
    assert one("select count(*),sum(inputs),sum(proofs) from focus join d using(b)")== (36,289,214)
    db.sql("""create table named as select block::int b,id::int rid,name,file,start_line,end_line from k
               where origin='project' and aux_rule='self'""")
    db.sql("""create table priority14 as select g.labels,g.kernel as c,n.rid as p,n.name,n.file,n.start_line,n.end_line,
        z.v,z.u,z.depth_all,z.next_all,z.depth_proof,z.next_proof from focus g join
        (select v,u,f.d depth_all,f.w next_all,t.d depth_proof,t.w next_proof
         from (from f where named) f full join (from t where named) t using(v,u)) z on z.v=g.b join named n on n.b=z.u""")
    assert one("select count(*),count(depth_all),count(depth_proof),countif(depth_all>1) from priority14")== (293,289,214,1)
    csv("cover-priority","from priority14 order by c,p")
    assert one(f"select count(*),countif(dist=1),countif(other=0),countif(proof_dist>0) from legs where {cond}")== (42,41,41,40)
    assert one("select visible_chain from fw where v=234531 and u=85491")== ('234531 232972 232971 85491',)
    csv("cover-alternates","""select id,side,p,c,u,v,other,heads,tops,fw.visible_chain,fw.expanded_chain,
          tw.visible_chain proof_chain from legs left join fw using(v,u) left join tw using(v,u)
          where other>0 or dist is null order by 1,2,3,4""")
    assert one("select count(*),countif(dist>0),countif(other>0),countif(tops>1) from legs")== (337,309,26,11)
    csv("cover-large","""with r as (select d.*,row_number() over(order by proofs desc,inputs desc,b) rk from d)
        select kernel,k.name,k.file,k.start_line,k.end_line,r.inputs,proofs,hidden,indirect,rk from r join k on kernel=k.id
        where rk<=25 order by rk""")
    assert one("""select count(*),countif(p.d>1),countif(f.v is null),countif(p.d=1 and f.v is null)
            from t p left join f using(v,u) where p.named""")== (1158587,8201,47530,41723)
    assert one("""select count(*) from f join d s on f.u=s.b join d c on f.v=c.b left join t p using(v,u)
            where f.named and c.th and s.th and p.v is null""")== (2564,)
    summary=dict(raw_pairs=14180180,internal=17045,full_links=13994041,full_covers=3005432,
            proof_links=3022595,proof_covers=2176993,named_blocks=804910,named_covers=2022995,
            named_proof_covers=1158587,only_in_proof=47530,only_in_full_between_theorems=2564,
            previous_declarations=331881,new_declarations=327354,pending_declarations=4527,declaration_denominator=803528,
            previous_pairs=7579594,new_pairs=184832,pending_pairs=8197645-802883,pair_denominator=8197645,
            distributions=rows("""select th,count(*) n,countif(inputs=0) no_inputs,countif(inputs=1) one_input,
              countif(inputs>=2) multiple,countif(hidden>0) with_hidden,max(inputs) max_inputs,
              countif(proofs=0) no_proofs,countif(proofs=1) one_proof,countif(proofs>=2) several_proofs,
              countif(indirect>0) with_helper,max(proofs) max_proof from d group by 1 order by 1"""),
            changes=rows("""select role14,count(*) n,countif(phase is null) new_pairs,
              countif(statement_scope='pending') new_declarations from assigned group by 1 order by 1"""))
    (out/"cover.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(summary)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
