"""Verify reported legs against parquet separately and reconcile supplementary Shore flags."""
import argparse
from collections import Counter
import json
from pathlib import Path

from connections import PRIORITY, read, write
from paths import check, connection

PINS = """d2197adb38e6516f3413c138c3bcbdc566f3ea2847709a19675103365baa41fd  aux-only-decls.tsv
c1dffda232479fb734273d63bab726ff7eb61b3cc28173205ba284097860cba8  duplicates-definitions.tsv
cdac718fe43f9de457767054971c084d923133a5e8b8fb8f76cb6916ff2283a4  duplicates-statements.tsv.gz
230179950d58f1ac0533f45ebf3eb933989f6adf453f8b8a17046e6575e8dea5  literature.tsv
ccdbe2ed9efc314429f269954471ab92bf1cad7412522498ae861ea1f9cf6ac4  mathlib-restatements.tsv
c9274555688884668938d4611264aefb3344bc87ed78e9796af1e2fb6a95e323  relevance-dropped-binders.tsv
34cb8f88b1eb115de86ceb0d59a9800131778863fc995d83b9a463b27600d543  relevance-dropped-deadlet.tsv
396d21cba220e52f4c60679f0d10b081a29e98e0904e32b824898a07424db8aa  removable-hypotheses-binders.tsv.gz
47ea1840c9a79d7adad4dbee8d26d98ff71cb10d75938672abd805b618ef623f  removable-hypotheses-deadlet.tsv.gz
"""
TABLES = "aux dd ds lit rest rb rd hb hd".split()


def tables(db, inputs):
    for key, row in zip(TABLES, PINS.splitlines(), strict=True):
        digest, file = row.split()
        path = inputs / "shore" / "data" / file
        check(path, digest)
        db.read_csv(str(path), delimiter="\t", header=True, quotechar="", all_varchar=True).create_view(key)


def verify(db, out):
    rows = read(out/"connections.csv")
    legs = json.loads((out/"legs.json").read_text())
    assert len(rows) == len(legs) == 264
    db.read_csv(str(out/"leg-nodes.csv"), header=True).create_view("nodes")
    db.read_csv(str(out/"connections.csv"), header=True).create_view("pairs")
    db.sql("""create table nearby as select src_id c,dst_id p,
               bit_or(if(via='type',1,2)) mask from e
               semi join nodes a on a.id=src_id semi join nodes b on b.id=dst_id
               where via in ('type','value') and src_id<>dst_id group by 1,2""")
    direct = {(p,c):m for p,c,m in db.sql("select p,c,mask from nearby").fetchall()}
    checks = Counter()
    edges = set()
    for r in rows:
        a, b = int(r["left_kernel"]), int(r["right_kernel"])
        data = legs["/".join(r[k] for k in ("id","left","right","test"))]
        assert int(r["raw_direct_mask"]) == direct.get((a,b),0)
        assert data["meetings"] == list(map(int,r["tied_meetings"].split()))
        for side, start in [("left",a),("right",b)]:
            leg = data[side]
            ids = leg["ids"]
            assert len(ids)-1 == int(r[side+"_hops"])
            if not ids:
                assert not data["meetings"] and r["relation"] == "separate"
                continue
            assert ids[0] == start and ids[-1] == int(r["meeting"]) == data["meetings"][0]
            for u,v,m in zip(ids[:-1],ids[1:],leg["masks"],strict=True):
                assert direct[u,v] == m and (r["test"] != "value" or m & 2)
                checks[r["test"]] += 1
                edges.add((u,v))
    # Owner equivalence is an alternative grouping, never an edit to the raw graph.
    db.sql("""create table owned as
       select k.id,k.shared_aux,k.name,k.decl,n.id as main
       from nodes n join k on n.name=k.decl where k.origin='project'""")
    db.sql("""create table refs as
        select b.main l,a.main r,b.id p,a.id c, b.shared_aux or a.shared_aux as shared,
               bit_or(if(via='type',1,2)) mask
        from e join owned a on a.id=src_id join owned b on b.id=dst_id
        where via in ('type','value') and a.main<>b.main group by 1,2,3,4,5""")
    db.sql("""create table projections as
       select id, left_kernel,right_kernel,original_direct,raw_direct_mask,
         coalesce(bit_or(mask) filter(where not shared),0) owner_mask,
         coalesce(bit_or(mask),0) including_shared_mask,
         count(p) as underlying_pairs,
         string_agg(p::varchar || '>' || c::varchar || '/' || mask::varchar ||
           if(shared,'*',''), ' ' order by p,c) as evidence
       from pairs left join refs on l=left_kernel and r=right_kernel
       where test='type_or_value' and original_direct is not null group by 1,2,3,4,5""")
    db.sql("select * from projections order by id").write_csv(str(out/"owners.csv"),header=True)
    assert db.sql("select count(*) from projections").fetchone()[0] == 63
    return dict(distinct_edges_checked=len(edges), occurrences=dict(checks),
                owner_disagreements=db.sql("""select id,original_direct,owner_mask,including_shared_mask
                 from projections where original_direct<>owner_mask order by id""").fetchall())


def reconcile(db,out):
    db.sql("""create table exceptions as
      select x.comparison,x.declaration_id,x.name,x.file,x.line,x.decl,x.main_id,x.start_line,
        x.export_mask,x.own_mask,x.n_shared_aux_in_cone,k.id exact_kernel,k.decl exact_owner,
        k.file exact_file,k.start_line exact_start,k.in_cone exact_in_cone,
        other.declaration_id earlier_exact_other_id,other.file earlier_exact_other_file,
        case when x.comparison='mask_difference' then 'different_roots'
             when x.comparison='folded_only' then if(aux.decl is not null,'shared_only','outside_owned_no_shared')
             when x.comparison='shore_only' then if(other.declaration_id is not null,'name_elsewhere','owner_only')
             when alt.decl is not null then 'name_elsewhere'
             when k.name is not null then 'exact_kernel_only'
             else 'no_exact_kernel' end detail
        from (select * from x where comparison<>'agree') x
        left join k on k.name=x.name
        left join aux on aux.decl=x.decl
        left join x alt on alt.comparison='shore_only' and alt.decl=x.name
        left join x other on other.comparison='no_same_file_name' and other.name=x.decl
        order by x.comparison,x.file,x.line,x.decl,x.name""")
    db.sql("select * from exceptions order by comparison,file,line,decl,name").write_csv(
        str(out/"exceptions.csv"),header=True)
    assert db.sql("select count(*) from exceptions").fetchone()[0] == 2270
    return db.sql("select comparison,detail,count(*) from exceptions group by 1,2 order by 1,2").fetchall()


def flags(db,base,out):
    anchor = read(base/"anchor-spans.csv")
    ids = sorted({int(r["main_id"]) for r in anchor})
    priority = sorted({int(r[s+"_kernel"]) for r in read(out/"connections.csv")
                       if r["id"] in PRIORITY for s in ("left","right")})
    db.execute("create table aa as select unnest(?) as id",[ids])
    db.execute("create table pp as select unnest(?) as id",[priority])
    # Duplicate and literature tables use declaration names. Hypothesis tables
    # refer to individual constants. Never transfer a flag from an auxiliary.
    db.sql("""create table flags as
       select x.declaration_id,x.main_id,x.decl,x.comparison,
         dd.cluster as definition_group,ds.cluster as statement_group,
         rest.twin as restatement,lit.n as literature_hits,
         hb.removable as binder_positions,hd.removable as deadlet_positions,
         rb.decl is not null dropped_binder,rd.decl is not null dropped_deadlet,
         aa.id is not null is_anchor,pp.id is not null is_priority
       from x left join dd using(decl) left join ds using(decl) left join rest using(decl)
       left join (select statement,count(*) n from lit group by 1) lit on lit.statement=x.decl
       left join hb on hb.name=if(x.main_id is null,null,x.decl)
       left join hd on hd.name=if(x.main_id is null,null,x.decl)
       left join rb using(decl) left join rd using(decl)
       left join aa on aa.id=x.main_id left join pp on pp.id=x.main_id""")
    assert db.sql("select count(*) from flags").fetchone()[0] == db.sql("select count(*) from x").fetchone()[0]
    db.sql("select * exclude(decl), if(declaration_id is null,decl,null) as unmatched_name from flags order by declaration_id,decl").write_parquet(
        str(out/"flags.parquet"),compression="zstd")
    db.sql("""select n.id,n.name,n.matched_owner,f.is_anchor,f.is_priority,f.definition_group,
       f.statement_group,f.restatement,f.literature_hits,hb.removable as binder_positions,
       hd.removable as deadlet_positions,rb.decl is not null dropped_binder,rd.decl is not null dropped_deadlet
       from nodes n left join flags f on f.main_id=n.id
       left join hb on hb.name=n.name left join hd on hd.name=n.name
       left join rb on rb.decl=n.name left join rd on rd.decl=n.name order by n.id""").write_csv(
        str(out/"leg-flags.csv"),header=True)
    db.read_csv(str(out/"leg-flags.csv"),header=True).create_view("leg_flags")
    rows = []
    for group, source in [("owned", "flags where comparison in ('agree','mask_difference','shore_only')"),
                          ("anchors", "flags where is_anchor"),("priority", "flags where is_priority"),
                          ("displayed", "leg_flags")]:
        q = db.sql(f"""select count(*) n,count(definition_group) definition_rows,
             count(statement_group) statement_rows,count(restatement) restatements,
             count(literature_hits) named_statements,count(binder_positions) binder_rows,
             count(deadlet_positions) deadlet_rows,sum(dropped_binder::int) dropped_binder,
             sum(dropped_deadlet::int) dropped_deadlet from {source}""")
        rows.append({"scope":group,**dict(zip(q.columns,q.fetchone()))})
    assert [r["n"] for r in rows] == [804912,157,len(priority),227]
    return rows


def priorities(db,base,out):
    extra = db.sql("""select src_id,dst_id,via from e
       where src_id in (1272096,1272109,1360100,1360158) and
             dst_id in (504823,1272096,1360096,1360100) order by 1,2""").fetchall()
    assert extra == [(1272096,504823,'value'),(1272109,1272096,'value'),
                     (1360100,1360096,'value'),(1360158,1360100,'value')]
    assert db.sql("""select count(*) from k where thm_mask=31 and
                     id in (504823,1272096,1272109,1360096,1360100,1360158)""").fetchone()[0] == 6
    cases = {r['id']:r for r in read(base/'history.csv')}
    nodes = {r['id']:r for r in read(out/'leg-nodes.csv')}
    leads = read(base/'junction-search.csv')
    rows = []
    for pair in read(out/'connections.csv'):
        label=pair['id']
        if pair['test']!='value' or label not in PRIORITY:
            continue
        hist=cases[label]
        n=nodes[pair['meeting']]
        row = {key:hist[key] for key in ['id','population','title','target','consumer_or_right_anchor',
                                         'grades_2019','grades_all','local_status','remaining']}
        row.update({key:pair[key] for key in ['left','right','relation','left_hops','right_hops','meeting']})
        row.update(meeting_declaration=n['name'],meeting_owner=n['matched_owner'],
                   meeting_source="https://github.com/leanprover-community/riemann-hypothesis/blob/"
                       "40e56bab026552e089d7afcfeff08d2defb9c005/"+n['file']+
                       "#L"+n['start_line']+"-L"+n['end_line'],
                   historical_leads_only=" | ".join(x['passage'] for x in leads if x['junction']==label),
                   new_whole_credit=0,independent_pair="unverified")
        rows.append(row)
    assert len(rows)==len(PRIORITY)==11
    write(out/'priorities.csv',sorted(rows,key=lambda x:x['id']))
    return extra


def main(inputs,base,out):
    db=connection(inputs)
    tables(db,inputs)
    db.read_parquet(str(base/"declarations.parquet")).create_view("x")
    results = dict(legs=verify(db,out),exceptions=reconcile(db,out),flags=flags(db,base,out),
                   arithmetic_uses=priorities(db,base,out))
    print(results)
    (out/"diagnostics.json").write_text(json.dumps(results,indent=2)+"\n")


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("inputs","base","out"):
        p.add_argument(name,type=Path)
    args=p.parse_args()
    main(args.inputs,args.base,args.out)
