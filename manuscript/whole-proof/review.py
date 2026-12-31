"""Check the bounded readings and reconcile additions without double counting."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from paths import connection

HERE = Path(__file__).resolve().parent
# ID to the role actually read in arithmetic.md and the two common readings.
COMMON = {
    1063436: "allChi passes the half-plane conclusion to the five endpoints",
    514599: "EveryCharacter specifies the principal exception at a nonzero level",
    514633: "everyCharacter instantiates the quantified row implication",
    533517: "strong row from the supplied theta-lift theorem",
    514632: "same row proof supplies two record fields and vwin_of_row",
    502037: "OpenImageCondition and the last argument receive the same row",
    556496: "seven inputs with the paired projections and covolume bundle",
    557713: "llOf_alt returns its first argument",
    554525: "UnusedSlot72 abbreviates True",
    556445: "trivial supplies the slot in 556493",
    514602: "VVle requires finite lengths separately from every sum",
    514603: "IsChiField fixes the stabilizer and embedding",
    514604: "WinPair fixes congruences, size and progression requirements",
    514605: "PageN fixes the permitted power of two",
    514606: "VAt binds the field and obstruction budget at one x",
    514607: "VWinAt fixes thresholds before the pair and interval",
    514608: "VWin specializes the cutoff exponent to 401",
}


def main(inputs, out):
    db = connection(inputs)
    q = db.execute
    db.read_parquet(str(out / "declarations.parquet")).create_view("x")
    db.read_csv(str(HERE / "endpoints.csv"), header=True).create_view("endpoints")
    db.read_csv(str(out / "relays.csv"), header=True).create_view("relays")
    db.read_csv(str(out / "legacy-exceptions.csv"), header=True).create_view("exceptions")
    assert q("""select count(*) from x join endpoints r on x.declaration_id=r.id
           and x.file=r.file and x.name=r.name and x.line=r.line and x.end_line=r.end_line
           and x.export_mask=r.mask and x.own_mask=r.shore_mask and x.main_id=r.shore_id
           where x.export_mask<>31""").fetchone() == (25,)
    # Keep types and values separately, including the same pair in both sets.
    edges = q("""select distinct p.id, c.declaration_id, e.via from e
                 join endpoints p on p.shore_id=e.dst_id
                 join x c on c.main_id=e.src_id""").fetchall()
    with (HERE / "endpoints.csv").open(encoding="utf8") as f:
        expected = {(int(r["id"]), int(user), via) for r in csv.DictReader(f)
                    for via in ("type", "value")
                    for user in r[f"shore_{via}_users"].split()}
    assert set(edges) == expected
    exception_rows = q("""select x.declaration_id, x.name, x.comparison, k.value_tree,
                          k.refs_value from exceptions l join x on x.declaration_id=l.consumer
                          left join k on x.main_id=k.id order by x.declaration_id""").fetchall()
    assert len(exception_rows) == 14 and sum((r[3] or 0) > 1 for r in exception_rows) == 13
    q("create table common(declaration_id bigint, reason varchar)")
    db.executemany("insert into common values (?,?)", list(COMMON.items()))
    assert q("""select count(*) from common join x using(declaration_id)
                where export_mask=31 and comparison='agree'""").fetchone() == (len(COMMON),)
    db.sql("""select c.*,x.name,x.file,x.start_line,x.end_line,x.main_id,
              x.nearest_next_consumer,x.reverse_index_status
              from common c join x using(declaration_id) order by declaration_id"""
           ).write_csv(str(out / "common.csv"), header=True)
    q("""create view added as select x.declaration_id, case
          when r.consumer is not null then 'single constant body'
          when ep.id is not null then 'endpoint'
          when cm.declaration_id is not null then 'common scope'
          else 'unassigned' end as reason
          from x left join relays r on r.consumer=x.declaration_id and r.match_kind='two_owners'
          left join endpoints ep on ep.id=x.declaration_id
          left join common cm on x.declaration_id=cm.declaration_id
          where x.reverse_index_status='unassigned_semantic_review'""")
    additions = dict(q("select reason,count(*) from added group by 1 order by 1").fetchall())
    assert sum(additions.values()) == 803528
    # Follow whole bodies to the first supplier outside the rule. A terminal
    # is still an obligation, even if many aliases have the same terminal.
    suppliers = dict(q("select consumer_kernel,supplier_kernel from relays").fetchall())
    terminal, lengths = {}, Counter()
    for origin in suppliers:
        path = [origin]
        while path[-1] in suppliers:
            nxt = suppliers[path[-1]]
            assert nxt not in path
            path.append(nxt)
        terminal[origin] = path[-1]
        lengths[len(path)-1] += 1
    with (out / "suppliers.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["consumer_kernel", "supplier_kernel", "first_outside_rule"])
        for c in sorted(suppliers):
            w.writerow([c, suppliers[c], terminal[c]])
    result = dict(earlier_unassigned=803528, dispositions=additions,
                  direct_endpoint_pairs=len({(s,t) for s,t,_ in edges}),
                  endpoint_references=dict(sorted(Counter(e[2] for e in edges).items())),
                  common_scope=len(COMMON), relay_lengths=dict(sorted(lengths.items())),
                  distinct_terminals=len(set(terminal.values())), legacy_exceptions=exception_rows)
    (out / "review.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print({k:v for k,v in result.items() if k != "legacy_exceptions"})


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", type=Path)
    p.add_argument("out", type=Path)
    a = p.parse_args()
    main(a.inputs, a.out)
