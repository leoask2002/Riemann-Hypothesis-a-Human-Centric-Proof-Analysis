"""Compare two declaration inventories and certify single-constant proof relays."""
import argparse
import json
from pathlib import Path
import tempfile
import zipfile

from paths import connection, check, HASHES

AUDIT = Path(__file__).resolve().parents[2] / "backwards-audit"
ZIPHASH = "4e383e01153c4ff17ff808f41728a8f43f0cdbf93fcfee6cac149f8c7524a408"


def bridge(inputs, out, tmp):
    db = connection(inputs)
    run = db.execute
    check(inputs / "decls.csv.gz", HASHES["decls.csv.gz"])
    archive = AUDIT / "rh-backwards-audit.zip"
    check(archive, ZIPHASH)
    with zipfile.ZipFile(archive) as z:
        for i in (1, 2):
            z.extract(f"declarations-{i}.csv.gz", tmp)
    run("""create table b as select * from read_csv(?, quote='"', escape='"',
        types={'operation_occurrences':'varchar','pilot_disposition':'varchar'})""",
        [str(tmp / "declarations-*.csv.gz")])
    run("""create table d as select decl,case when starts_with(decl,'_private.'||module||'.0.')
           then substr(decl,length('_private.'||module||'.0.')+1) else decl end short_name,
           substr(file,5) file, start_line, end_line, range_start_line, range_end_line,
           in_cone, generated, n_shared_aux_in_cone, command_kind
           from read_csv(?,quote='"',escape='"')""", [str(inputs / "decls.csv.gz")])
    run("create table legacy as select * from read_csv(?)", [str(AUDIT / "exact-alias-memberships.csv")])
    run("create table pairs as select * from read_csv(?)", [str(AUDIT / "explicit-pairs.csv")])
    run("create table anchors as select * from read_csv(?)", [str(out / "history-anchors.csv")])
    run("create table files as select * from read_csv(?)", [str(out / "files.csv")])
    db.read_parquet(str(out / "paths.parquet")).create_view("paths")
    # Keep shared helpers separate. A declaration may be used through an owned
    # constant even when its main constant is absent from this export.
    run("""create table own as select decl, bit_or(mask) own_mask,
        min(id) filter(where name=decl) main_id, count(*) owned_constants
        from k join paths using(id) where origin='project' and not shared_aux and decl is not null
        group by decl""")
    run("""create table x as select coalesce(b.file,d.file) file, b.* exclude(file),
        d.* exclude(file), own.* exclude(decl), case
        when b.declaration_id is null then 'shore_only'
        when d.decl is null then 'no_same_file_name'
        when not d.in_cone then 'folded_only'
        when b.export_mask<>own.own_mask then 'mask_difference'
        else 'agree' end as comparison
        from b full join d on d.short_name=b.name and d.file=b.file
        left join own on d.decl=own.decl
        where b.declaration_id is not null or d.in_cone""")
    assert run("""select count(*),count(distinct declaration_id),countif(declaration_id is not null),
        countif(in_cone),countif(in_cone is distinct from (own_mask is not null) and decl is not null),
        countif(decl is not null and (line<start_line or line>end_line)) from x""").fetchone()[1:] == (
        807003, 807003, 804912, 0, 0)
    assert run("select count(*) from x anti join files using(file)").fetchone() == (0,)
    # A single-node proof with a single value reference to a theorem can only
    # be a constant, possibly with universe levels. Do not group by spelling.
    run("""create table relay as select k.id consumer_kernel, k.decl consumer_decl,
            k.nlevels consumer_levels, p.id supplier_kernel, p.decl supplier_decl,
            p.name supplier_name, p.origin supplier_origin, p.aux_rule supplier_rule,
            k.thm_mask consumer_mask, p.thm_mask supplier_mask
          from k join e on k.id=e.src_id and e.via='value' join k p on p.id=e.dst_id
          where k.origin='project' and k.kind='theorem' and k.aux_rule='self'
            and k.name=k.decl and k.value_tree=1 and k.value_dag=1 and k.refs_value=1
            and p.kind='theorem' and k.id<>p.id""")
    assert run("""select count(*),count(distinct consumer_kernel),
        countif((consumer_mask & supplier_mask)<>consumer_mask) from relay""").fetchone() == (
        43131, 43131, 0)
    run("""create table relays as select r.*, c.declaration_id consumer, c.file, c.start_line,
        c.end_line, c.nearest_next_consumer, c.reverse_index_status, s.declaration_id producer,
        s.file supplier_file, s.start_line supplier_start, s.end_line supplier_end,
        l.consumer is not null as legacy_alias, p.semantic_disposition,
        case when r.supplier_origin<>'project' then 'import'
             when r.supplier_rule<>'self' then 'auxiliary'
             when c.declaration_id is null or s.declaration_id is null then 'unpaired'
             else 'two_owners' end as match_kind
        from relay r left join x c on r.consumer_kernel=c.main_id
        left join x s on r.supplier_kernel=s.main_id
        left join legacy l on c.declaration_id=l.consumer and s.declaration_id=l.producer
        left join pairs p on c.declaration_id=p.consumer and s.declaration_id=p.producer""")
    assert run("select count(*),count(file) from relays").fetchone() == (43131, 43131)
    run("""create table anchor_check as select a.*,x.file,x.start_line,x.end_line,x.comparison,
           x.main_id, x.own_mask, a.file_sha256=f.sha256 as same_bytes,
           a.cited_line between x.start_line and x.end_line as inside,
           r.supplier_kernel as forwarded_to_supplier
           from anchors a left join x using(declaration_id)
           left join files f on f.file=x.file left join relay r on r.consumer_kernel=x.main_id""")
    assert run("select count(*),countif(same_bytes) from anchor_check").fetchone() == (224, 224)
    report = {}

    def group(key, sql):
        report[key] = dict(run(sql).fetchall())

    group("declaration_comparison", "select comparison,count(*) from x group by 1 order by 1")
    group("single_constant_bodies", "select match_kind,count(*) from relays group by 1 order by 1")
    group("prior_status_two_owners", """select reverse_index_status,count(*) from relays
          where match_kind='two_owners' group by 1 order by 1""")
    group("prior_pair_status_two_owners", """select coalesce(semantic_disposition,'no explicit pair'),
          count(*) from relays where match_kind='two_owners' group by 1 order by 1""")
    group("anchor_span", """select case when inside then 'inside' when not inside then 'outside'
          else 'unknown' end status_text,count(*) from anchor_check group by 1 order by 1""")
    report["legacy_same_pair"] = run("select countif(legacy_alias) from relays").fetchone()[0]
    report["new_body_dispositions"] = run("""select count(distinct consumer) from relays
        where match_kind='two_owners' and reverse_index_status='unassigned_semantic_review'""").fetchone()[0]
    report["untagged_after_body_only"] = 803528 - report["new_body_dispositions"]
    report["type_or_role_review_still_required"] = True
    print(report, flush=True)
    (out / "bridge.json").write_text(json.dumps(report, indent=2) + "\n")
    # The full join preserves both differences. Matching only by name would
    # be unsafe for the private declarations or competing source locations.
    db.sql("""select x.*,f.file_id,r.supplier_kernel from x join files f using(file)
        left join relay r on r.consumer_kernel=x.main_id order by declaration_id,decl"""
           ).write_parquet(str(out / "declarations.parquet"), compression="zstd")
    for filename, query in {
        "relays": "select * from relays order by consumer_kernel",
        "projection-differences": "select * from x where comparison<>'agree' order by declaration_id,decl",
        "anchor-spans": "select * from anchor_check order by id,side,position",
        "legacy-exceptions": """select * from legacy anti join relays using(consumer,producer)
                                order by consumer""",
    }.items():
        db.sql(query).write_csv(str(out / (filename + ".csv")), header=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", type=Path)
    p.add_argument("out", type=Path)
    args = p.parse_args()
    with tempfile.TemporaryDirectory() as temp:
        bridge(args.inputs, args.out, Path(temp))
