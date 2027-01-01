"""Recover individually typed pairs from saved database traversals, not from reachability alone."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
from hashlib import sha256
import json
import sys
import duckdb

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXPORTS = range(1022210, 1022215)
KIND = dict(type=1, body=2, both=3)


def rows(path):
    with (ROOT / path).open(newline="") as f:
        yield from csv.DictReader(f, delimiter="\t" if path.endswith(".tsv") else ",")


def load(path):
    return json.loads((ROOT / path).read_text())


def sequence(path, key, ids, flags):
    assert len(flags) == max(0, len(ids) - 1)
    for i, (p, c, k) in enumerate(zip(ids, ids[1:], flags)):
        yield path, str(key), i, p, c, k


def recover():
    path = "manuscript/v2/checks/endpoint-edges.tsv"
    for i, r in enumerate(rows(path), 2):
        yield path, str(i), 0, int(r["producer"]), int(r["consumer"]), KIND[r["kind"]]
    path = "manuscript/v2/checks/endpoint-replay.py"
    yield path, "input to allChi", 0, 514633, 1063436, 2
    path = "analysis/pillars/witness_paths.json"
    for i, r in enumerate(load(path)["paths"]):
        for j, (p, c, k) in enumerate(r["edges"]):
            yield path, str(i), j, p, c, k
    path = "manuscript/v2/route/paths.json"
    for root, data in load(path).items():
        for p, (c, k) in data["edges"].items():
            yield path, root + "/" + p, 0, int(p), c, k
    for path in ("proof-comprehension-v3/checks/junction-paths.json", "reconstruction-v2/independent-paths.json"):
        for i, r in enumerate(load(path)["checks"]):
            yield from sequence(path, i, r["node_ids_in_forward_order"], [KIND[x] for x in r["use_by_successive_edge"]])
    path = "reconstruction-v2/omission-routes.json"
    for key, route in load(path).items():
        yield from sequence(path, key, [r["id"] for r in route], [r["incoming_edge_mask"] for r in route[1:]])
    path = "reconstruction-v2/junction-routes.json"
    for i, r in enumerate(load(path)):
        for direction in ("forward", "reverse"):
            row = r[direction]
            yield from sequence(path, f"{i}/{direction}", row["ids"], row["masks"])
    path = "backwards-audit/junctions.csv"
    for r in rows(path):
        a = json.loads(r["selected_mediated_paths_json"])
        for direction in ("forward", "reverse"):
            a[direction] = json.loads(r[f"formal_{direction}_path_json"])
        for k, row in a.items():
            if row is None:
                continue
            yield from sequence(path, r["id"] + "/" + k, row["ids"], row["masks"])
    for file, container, seq, masks in (
        ("v3/route-evidence", "paths", "nodes", "mask"),
        ("v3/adjacent-route", "paths", "nodes", "edge_masks"),
        ("v3-1/routes", "routes", "nodes", "edge_masks"),
        ("v3-2/routes", "routes", "nodes", "type_body_masks"),
        ("v3-3/routes", "routes", "nodes", "type_body"),
        ("v3-4/routes", "paths", "path", "type_body"),
        ("v3-4-followup/routes", "paths", "path", "type_body"),
    ):
        path = "reconstruction-" + file + ".json"
        for key, row in load(path)[container].items():
            ids = row[seq]
            assert not ids or key == f"{ids[0]}>{ids[-1]}"
            yield from sequence(path, key, ids, row[masks])


def run(inv, env, prior, lean, out):
    if not __debug__:
        raise ValueError("Enable assertions")
    out.mkdir(exist_ok=True)
    with (out / "route-hops.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["source", "route_key", "offset", "producer", "consumer", "flag"])
        for r in recover():
            assert r[3] != r[4] and r[5] in (1,2,3), r
            w.writerow(r)
    db = duckdb.connect()
    db.sql("set threads=4;set memory_limit='3GB'")
    db.read_csv(str(out / "route-hops.csv"), header=True).create_view("hops")
    db.read_csv(str(ROOT / "backwards-audit/explicit-pairs.csv"), header=True).create_view("ep")
    for k, v in dict(x=inv/"declarations",t=env/"env-tests",prior=prior/"credits").items():
        db.read_parquet(str(v.with_suffix(".parquet"))).create_view(k)
    db.sql("""create temp table h as select producer,consumer,min(flag) flag,max(flag) hi,
        count(*) occurrences,count(distinct source) files from hops group by all""")
    print(db.sql("select count(*),sum(occurrences),sum(flag!=hi) from h").fetchall())
    db.sql("""create temp table detail as
        select h.*,ep.kind_mask,prior.phase,a.nearest_next_consumer=consumer as successor_record,
          t.f,t.plain,t.known,t.bad_mask,t.bad_distance,t.bad_tie,t.bad_cut,
          a.name supplier,b.name user_name,a.file supplier_file,a.line supplier_line,
          a.start_line supplier_start,a.end_line supplier_end,b.file user_file,b.line user_line,
          b.start_line user_start,b.end_line user_end,a.export_mask am,b.export_mask bm,
          a.kind supplier_kind,b.kind user_kind,a.main_id supplier_kernel,b.main_id user_kernel,t.best,t.exact_files
        from h left join ep using(producer,consumer) left join prior using(producer,consumer)
        left join t using(producer,consumer) left join x a on a.declaration_id=producer
        left join x b on b.declaration_id=consumer""")
    def one(q):
        return db.sql(q).fetchone()
    def write(name,q):
        db.sql(q).write_csv(str(out/(name+".csv")),header=True)
    assert one("""select count(*),countif(flag<>hi),countif(kind_mask<>flag),countif(am is null),
        countif(bm is null),countif(successor_record),count(kind_mask),countif(kind_mask is not null and successor_record),
        countif(phase is null and bm>0),countif(f<>flag),countif(f<>flag and kind_mask is null),
        countif(bad_mask or bad_distance or bad_tie or bad_cut) from detail""") == (707,0,0,0,2,633,67,65,70,23,21,0)
    assert one("""select count(*) from detail where bm>0 and
        (f is null or (f<>flag and (f<>3 or flag<>2)) or am&bm<>bm or
        (phase is null)<>(not successor_record and kind_mask is null))""") == (0,)
    assert one("select count(*),count(distinct (producer,consumer)) from prior") == (807670,807670)
    adjacent=load("reconstruction-v3/adjacent-route.json")
    assert adjacent["exports_by_anchor"]["247090"] == []
    assert db.sql("select producer,consumer from detail where bm is null order by 1").fetchall()==[(15286,247090),(15287,247090)]
    db.sql("""create temp table extra as select *,
        case when plain is null then 'shared helper only'
          when supplier_kind='theorem' and user_kind='theorem' then 'theorem body reference'
          when flag=1 then 'statement only'
          when flag=3 then 'statement and value'
          else 'non-theorem value reference' end as role
        from detail where phase is null and bm>0""")
    assert one("""select count(*),countif(exact_files),countif(best=2),countif(best=1),countif(f=flag),
          countif(am=31 and bm=31),countif(role='theorem body reference') from extra""") == (70,70,6,64,66,52,17)
    db.read_parquet(str(inv/"constants.parquet")).create_view("k")
    assert one("""select count(*) from extra d join k a on supplier_kernel=a.id join k b on user_kernel=b.id
          where supplier=a.name and user_name=b.name and a.file='src/'||supplier_file and b.file='src/'||user_file
          and (supplier_start,supplier_end,user_start,user_end)=(a.start_line,a.end_line,b.start_line,b.end_line)""") == (70,)
    for tab in ("nodes","links","join"):
        db.read_parquet(str(env/("env-"+tab+".parquet"))).create_view("env_"+tab)
    db.sql("""create table helpers as select producer,consumer,u.name as helper,j.id as helper_env,
        l.flags helper_flags from extra e join env_join a on a.old_id=e.producer join env_join j on j.parent=a.id
        join env_links l on l.p=j.id join env_join b on l.c=b.id and b.old_id=e.consumer
        join env_nodes u on u.id=j.id where plain is null and j.id<>a.id and not j.guess""")
    assert one("select count(*),count(distinct (producer,consumer)),countif(helper_flags=2) from helpers") == (6,6,6)
    assert one("""select count(*) from extra join helpers using(producer,consumer)
        where helper<>supplier||'._proof_1'""") == (0,)
    write("route-detail","from detail order by producer,consumer")
    write("route-added","""select producer,consumer,role,flag,plain,known,f,supplier_kernel,user_kernel,
        supplier,supplier_file,supplier_start,supplier_end,user_name,user_file,user_start,user_end,
        am,bm,helper,helper_env,occurrences,files
        from extra left join helpers using(producer,consumer) order by producer,consumer""")
    write("route-labels","""select producer,consumer,flag,f,plain,known,kind_mask,successor_record,
        supplier,user_name from detail where flag<>f order by producer,consumer""")
    write("route-sources","""select source,count(*) occurrences,count(distinct (producer,consumer)) distinct_here,
        count(distinct (producer,consumer)) filter(phase is null and bm>0) outside_both_inside,
        count(distinct (producer,consumer)) filter(bm is null) outside_cone
        from hops join detail using(producer,consumer) group by source order by source""")
    write("route-typed","""select producer,consumer,flag from detail where bm>0 order by producer,consumer""")
    with (out/"route-hashes.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["input","start","end","file_sha256","span_sha256"])
        for (path,) in db.sql("select distinct source from hops order by source").fetchall():
            w.writerow([path,"","",sha256((ROOT/path).read_bytes()).hexdigest(),""])
        for path,lo,hi,line in db.sql("""select supplier_file,supplier_start,supplier_end,supplier_line from extra
            union select user_file,user_start,user_end,user_line from extra order by 1,2,3,4""").fetchall():
            buf=(lean/"src"/path).read_bytes()
            lines=buf.splitlines()
            assert 1<=lo<=line<=hi<=len(lines)
            w.writerow(["src/"+path,lo,hi,sha256(buf).hexdigest(),sha256(b"\n".join(lines[lo-1:hi])).hexdigest()])
    print(db.sql("select role,count(*) from extra group by role order by role").fetchall())


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
