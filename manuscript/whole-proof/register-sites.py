"""Place the source screen alongside every recorded route and the 197 wider entries."""
from argparse import ArgumentParser
from collections import Counter
import hashlib
import json
from pathlib import Path

from connections import write
from paths import check, connection, HASHES
from second import read

HERE=Path(__file__).resolve().parent
SRC="https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/"


def main(inputs,base,prev,out,src):
    db=connection(inputs)
    check(inputs/"decls.csv.gz",HASHES["decls.csv.gz"])
    db.read_parquet(str(base/"declarations.parquet")).create_view("x")
    db.read_csv(str(inputs/"decls.csv.gz"),header=True,quotechar='"',escapechar='"').create_view("decls")
    db.read_csv(str(base/"history.csv"),header=True).create_view("hist")
    db.read_parquet(str(out/"site-pairs.parquet")).create_view("pairs")
    db.read_parquet(str(out/"theorem-screen.parquet")).create_view("screen")
    db.read_parquet(str(prev/"successors.parquet")).create_view("s")
    db.read_csv(str(out/"written.csv"),header=True).create_view("written")
    db.read_csv(str(prev/"arguments.csv"),header=True).create_view("args")
    db.read_csv(str(out/"unique.csv"),header=True).create_view("unq")
    db.read_csv(str(HERE/"receipts"/"leg-nodes.csv"),header=True).create_view("nodes")
    db.read_csv(str(base/"files.csv"),header=True).create_view("files")
    db.sql("""create table wide_targets as select id,ref,
              split_part(split_part(ref,'/src/',2),'#',1) file,split_part(ref,'#L',2)::int cited
          from (select id,unnest(string_split(target,' ')) as ref from hist where population='wider')
          where contains(ref,'/riemann-hypothesis/blob/')""")
    db.sql("""create table mapped as select w.id,w.ref,w.cited,w.file,d.start_line,d.end_line,d.command_kind,d.decl,
           d.in_cone,d.n_constants_in_cone,d.n_shared_aux_in_cone,f.sha256,
           x.declaration_id,x.main_id,x.own_mask,x.nearest_next_consumer,s.evidence,t.name nearest_name,
           t.file nearest_file,t.start_line nearest_start,t.end_line nearest_end,
           p.first_hit,p.first_strict
           from wide_targets w join decls d on d.file='src/'||w.file and w.cited between d.start_line and d.end_line
           join files f on w.file=f.file left join x on x.decl=d.decl and x.file=w.file
           left join s on s.producer=x.declaration_id left join x t on t.declaration_id=x.nearest_next_consumer
           left join pairs p on p.p=x.main_id and p.c=t.main_id""")
    assert db.sql("select count(*),count(distinct ref),countif(in_cone),countif(own_mask=31) from mapped").fetchone()==(20,20,14,14)
    for url,file,lo,hi,digest in db.sql("select ref,file,start_line,end_line,sha256 from mapped").fetchall():
        assert url.startswith(SRC+file+"#L")
        blob=(src/file).read_bytes()
        assert hashlib.sha256(blob).hexdigest()==digest and 1<=lo<=hi<=len(blob.split(b'\n'))
    db.sql("""select h.id,h.scope,h.title,h.wider_candidate,h.catalogue_span,h.target as original_target,
          case when m.in_cone then 'in all five' when m.in_cone=false then 'outside five' else 'no pinned Lean target' end as reach,
          m.* exclude(id,file,nearest_file),?||m.file||'#L'||m.start_line||'-L'||m.end_line as source_span,
          ?||m.nearest_file||'#L'||m.nearest_start||'-L'||m.nearest_end as nearest_span
       from hist h left join mapped m on h.id=m.id where population='wider'
       order by h.id,m.ref""",params=[SRC,SRC]).write_csv(str(out/"wider-targets.csv"),header=True)
    # Separately look up the actual written marker for any producer, irrespective of its nearest archived successor.
    db.sql("""select m.id,m.decl supplier,m.main_id,z.c consumer_kernel,k.name as consumer,
           x.declaration_id consumer_owner,m.nearest_next_consumer=x.declaration_id as nearest,
           w.line,w.column_num,w.token,w.marker,u.resolves,?||x.file||'#L'||w.line as source
           from mapped m join pairs z on z.p=m.main_id join k on k.id=z.c join x on x.main_id=z.c
           join written w using(c,p) join unq u using(token) order by m.id,z.c,w.line,w.column_num""",
           params=[SRC]).write_csv(str(out/"wider-sites.csv"),header=True)
    # Check every consecutive step in the three supplementary wider readings.
    paths={"C04":[[541,507922,507923,507925],[541,479811,479812,479814]],
           "C07":[[33723,672708,672711]],"C16":[[1014746,1014747,1015786,1015787]]}
    write(out/"chain-inputs.csv",[dict(label=i,producer=a,consumer=b)
          for i,seqs in paths.items() for seq in seqs for a,b in zip(seq,seq[1:])])
    db.read_csv(str(out/"chain-inputs.csv"),header=True).create_view("links")
    db.sql("""create table chain as select l.*,a.decl supplier,b.decl receiver,
          a.main_id p,b.main_id c,a.own_mask ap,b.own_mask bp,a.export_mask ae,b.export_mask be,
          ?||a.file||'#L'||a.start_line||'-L'||a.end_line as source,
          ?||b.file||'#L'||b.start_line||'-L'||b.end_line as use_span
          from links l join x a on a.declaration_id=l.producer join x b on b.declaration_id=l.consumer""",params=[SRC,SRC])
    db.read_parquet(str(out/"direct.parquet")).create_view("direct")
    assert db.sql("""select count(*),countif(ap=31 and bp=31 and ae=31 and be=31)
                     from chain join direct using(p,c)""").fetchone()==(11,11)
    db.sql("select * from chain order by label,producer,consumer").write_csv(str(out/"wider-chains.csv"),header=True)
    db.read_parquet(str(out/"subjects.parquet")).create_view("ss")
    db.sql("""select n.declaration_id,n.id,n.name,n.nearest_next_consumer,n.min_distance,
             s.total,s.anchored_project,?||n.file||'#L'||n.start_line||'-L'||n.end_line as source
             from screen s join ss n on s.c=n.id
             where prior_scope='pending' and anchored>=2 and anchored=total
             order by min_distance,n.id""",params=[SRC]).write_csv(str(out/"multi-sites.csv"),header=True)
    assert len(read(out/"multi-sites.csv"))==535
    # A pair of historical anchors can be a meeting, include an empty leg or be outside this theorem-only screen.
    legs=json.loads((HERE/"receipts"/"legs.json").read_text())
    nodes={int(n['id']):n for n in read(HERE/"receipts"/"leg-nodes.csv")}
    hits={(p,c):(a,b) for p,c,a,b in db.sql("""select p,c,first_hit,first_strict from pairs
         semi join nodes n on n.id=p semi join nodes r on r.id=c""").fetchall()}
    thms={v for v, in db.sql("select c from screen").fetchall()}
    orig={(p,c):int(i) for p,c,i in db.sql("select kernel,main_id,index from args").fetchall()}
    rows=[]
    for a in read(HERE/"receipts"/"connections.csv"):
        if a["test"]!="value":
            continue
        key="/".join(a[t] for t in ("id","left","right","test"))
        data=legs[key]
        edges=[]
        for side in ["left","right"]:
            ids=data[side]["ids"]
            for p,c in zip(ids,ids[1:]):
                loc,precise=hits.get((p,c),("",""))
                in_scope=p in thms and c in thms
                assert not loc or in_scope
                consumer=nodes[c]
                edges.append(dict(side=side,p=p,c=c,producer=nodes[p]['name'],consumer=consumer["name"],
                            scope="unique suffix" if precise else "local suffix" if loc else "no marker" if in_scope else "other term",
                            first_marker=loc,first_unique=precise,closed_term_position=orig.get((p,c),""),
                            caller=SRC+consumer['file'].removeprefix("src/")+f"#L{consumer['start_line']}-L{consumer['end_line']}"))
        if not edges:
            edges=[dict(side="",p="",c="",producer="",consumer="",scope="no edge",first_marker="",
                        first_unique="",closed_term_position="",caller="")]
        for e in edges:
            rows.append({**{t:a[t] for t in ("id","population","left","right","relation","meeting")},**e})
    write(out/"route-sites.csv",rows)
    assert len({r["id"] for r in rows})==100
    assert len({(r["id"],r["left"],r["right"]) for r in rows})==132
    wide=read(out/"wider-targets.csv")
    report=dict(wider=Counter({t:len({r['id'] for r in wide if r['reach']==t}) for t in sorted({r['reach'] for r in wide})}),
             wider_sites=len(read(out/"wider-sites.csv")),
             by_group={pop:dict(sorted(Counter(r['scope'] for r in rows if r['population']==pop).items()))
                       for pop in sorted({r['population'] for r in rows})})
    assert sum(report["wider"].values())==197
    (out/"register-sites.json").write_text(json.dumps(report,indent=2)+"\n")
    print(report)


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    for k in ("inputs","base","previous","out","src"):
        p.add_argument(k,type=Path)
    a=p.parse_args()
    main(a.inputs,a.base,a.previous,a.out,a.src)
