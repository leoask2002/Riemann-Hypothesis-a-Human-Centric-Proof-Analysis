"""Rebuild the paired reading of new consumers reached on three priority detours."""
import csv
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from string import ascii_uppercase
import re
import sys

from paths import ROOTS, check, connection

HERE = Path(__file__).resolve().parent
R = HERE / "receipts"
TARGETS = {(142831, 142798), (240310, 88181), (245508, 203032)}


def read(path, **kwargs):
    with path.open(newline="") as f:
        return list(csv.DictReader(f, **kwargs))


def write(out, name, header, rows):
    with (out / ("scope-" + name + ".csv")).open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)


def digest(lines, lo, hi):
    assert 1 <= lo <= hi <= len(lines)
    return sha256("\n".join(lines[lo-1:hi]).encode()).hexdigest()


def mode(a, b):
    if "context" in (a, b):
        return "context"
    return "same" if a == b else "different"


def run(work, index, nesting, lean, out):
    db = connection(work)
    out.mkdir(parents=True, exist_ok=True)
    for directory, name in [(index, "address"), (nesting, "nesting")]:
        for rec in read(R / (name + "-digest.csv")):
            check(directory / rec["file"], rec["sha256"])
    for name, file in [("idx", index / "pairs.csv"), ("dist", nesting / "distances.csv"),
                       ("arcs", nesting / "arcs.csv"), ("prior", R / "nesting-register.csv")]:
        db.read_csv(str(file), header=True).create_view(name)

    # Select every new consumer with two or more inputs on the recorded routes.
    # The separate scope report checks the routes against the full body graph.
    old = {int(r["c"]) for r in read(R / "address-sites.csv")} | {1247196}
    assert len(old) == 197
    roots = dict(db.execute("select name,id from k where name=any(?)", [list(ROOTS)]).fetchall())
    seen, vertices = set(), set()
    for row in read(R / "scope-detours.csv"):
        key = int(row["avoid"]), int(row["destination"])
        if key not in TARGETS:
            continue
        root = int(row["root"])
        path = [int(i) for i in row["route"].split(">")]
        assert path[0] == roots[ROOTS[root-1]] and path[-1] == key[1] and key[0] not in path
        assert (key, root) not in seen
        seen.add((key, root))
        vertices.update(path)
    assert seen == {(t, r) for t in TARGETS for r in range(1, 6)}
    assert len(vertices) == 36 and len(vertices - old) == 23
    inputs = defaultdict(list)
    for c, p, d in db.execute("select c,p,depth from arcs where c=any(?) order by c,p",
                              [sorted(vertices - old)]).fetchall():
        assert d == 1
        inputs[c].append(p)
    assert vertices - old - inputs.keys() == {88182, 88183, 88185}
    assert {c for c, ps in inputs.items() if len(ps) == 1} == {967889, 1484707, 1484723, 1484728}
    sites = {c: ps for c, ps in inputs.items() if len(ps) >= 2}
    keys = [(c, p) for c, ps in sites.items() for p in ps]
    assert len(sites) == 16 and len(keys) == 121
    ids = sorted(set(sites) | {p for c, p in keys})
    loc = {i: (n, f, lo, hi) for i, n, f, lo, hi in db.execute(
        """select id,name,file,start_line,end_line from k where id=any(?)
           and origin='project' and kind='theorem' and aux_rule='self'""", [ids]).fetchall()}
    assert sorted(loc) == ids
    keyfile = read(HERE / "scope-reading-key.tsv", delimiter="\t")
    assert [(int(r["c"]), int(r["p"])) for r in keyfile] == keys
    for (c, p), row in zip(keys, keyfile):
        assert loc[c] == (row["name"], row["file"], int(row["lo"]), int(row["hi"]))
        assert loc[p] == (row["supplier"], row["source"], int(row["start"]), int(row["end"]))
        assert int(row["depth"]) == 1

    db.execute("create temp table sites as select unnest(?) as c", [sorted(sites)])
    db.sql("""create temp table pairs as select i.*,left_to_right,right_to_left
              from idx i join dist using(ordinal)""")
    rows = db.sql("""select ordinal,c,left_id,right_id,body_mask,right_to_left from pairs join sites using(c)
                     where left_depth=1 and right_depth=1 and full_mask=body_mask and left_to_right=0
                     order by c,left_id,right_id""").fetchall()
    assert len(rows) == 790 and len({o for o, *_ in rows}) == len(rows)
    assert [(c, i, j) for _, c, i, j, *_ in rows] == [
        (c, i, j) for c, ps in sites.items() for i, j in combinations(ps, 2)]
    assert db.sql("select count(*) from pairs join sites using(c)").fetchone() == (790,)
    assert db.sql("select count(*) from pairs").fetchone() == (4880686,)
    assert db.sql("""select count(*),count(distinct ordinal),count(distinct c)
                     from prior t join pairs b using(ordinal,c,left_id,right_id)
                     where t.mask=b.body_mask and t.hops=b.right_to_left""").fetchone() == (5016, 5016, 120)
    assert db.sql("select count(*) from prior join sites using(c)").fetchone() == (0,)

    def reader(name):
        values = read(HERE / ("scope-" + name + ".tsv"), delimiter="\t",
                      fieldnames="c p role lo hi reason".split())
        assert [(int(r["c"]), int(r["p"])) for r in values] == keys
        result = {}
        for (c, p), r in zip(keys, values):
            assert None not in r and re.fullmatch("[a-z][a-z0-9_]*", r["role"]) and r["reason"].strip()
            a, b = int(r["lo"]), int(r["hi"])
            assert loc[c][2] <= a <= b <= loc[c][3]
            result[c, p] = r["role"], a, b
        assert sum(role == "context" for role, a, b in result.values()) == 4
        return result

    first, second = reader("first"), reader("second")
    decisions = read(HERE / "scope-decisions.tsv", delimiter="\t")
    policy = {int(r["c"]): (set(r["together"].split()) - {"-"}, r["reason"]) for r in decisions}
    assert len(policy) == len(decisions) == 7
    text = {i: (lean / f).read_text().splitlines() for i, (n, f, lo, hi) in loc.items()}
    hashes = {i: digest(text[i], lo, hi) for i, (n, f, lo, hi) in loc.items()}
    labels = {}
    spans = []
    for c, p in keys:
        assert (first[c, p][0] == "context") == (second[c, p][0] == "context")
        labels[c, p] = ascii_uppercase[sites[c].index(p)]
        span = [c, p, labels[c, p], hashes[c], hashes[p]]
        for data in [first, second]:
            role, a, b = data[c, p]
            span.extend([role, a, b, digest(text[c], a, b)])
        spans.append(span)
    write(out, "spans", "c p label consumer_sha256 supplier_sha256 first lo1 hi1 sha256_1 second lo2 hi2 sha256_2", spans)

    disputed = defaultdict(set)
    readings, disputes, by_key = [], [], {}
    for o, c, i, j, mask, hops in rows:
        ls = labels[c, i] + labels[c, j]
        x, y = [mode(data[c, i][0], data[c, j][0]) for data in (first, second)]
        proposed = x
        if x != y:
            keep, reason = policy[c]
            assert reason and "context" not in (x, y)
            disputed[c].add(ls)
            proposed = "same" if ls in keep else "different"
            spans_ij = [d[c, p] for d in (first, second) for p in (i, j)]
            low, high = min(r[1] for r in spans_ij), max(r[2] for r in spans_ij)
            disputes.append([o, c, ls, i, j, x, y, proposed, low, high, digest(text[c], low, high), reason])
        by_key[c, i, j] = proposed
        readings.append([o, c, i, j, mask, hops, ls, x, y, proposed, x == "context", x != y])
    assert set(policy) == set(disputed) and len(disputes) == 34
    assert all(keep <= disputed[c] for c, (keep, _) in policy.items())
    for c, ps in sites.items():
        for i, j, k in combinations(ps, 3):
            # Exactly two equalities would violate transitivity of the proposed grouping.
            assert sum(by_key[c, a, b] == "same" for a, b in ((i, j), (j, k), (i, k))) != 2
    print("Readings", Counter((r[7], r[8]) for r in readings), "proposed", Counter(by_key.values()))
    write(out, "readings", "ordinal c left_id right_id mask hops labels first second disposition context disagreement",
          sorted(readings))
    write(out, "disputes", "ordinal c labels left_id right_id first second proposed lo hi span_sha256 reason",
          sorted(disputes))

    # Legacy disagreement on the priority set includes changes in supports.
    # Preserve its flag. Only the new batch derives disagreement from unequal roles.
    db.read_csv(str(out / "scope-readings.csv"), header=True).create_view("added")
    db.sql("""create temp table reviewed as
           select * from prior union all by name select * exclude(labels), 'detour' as batch from added""")
    assert db.sql("""select count(*),count(distinct ordinal),count(distinct c),countif(context),
                     countif(disagreement),countif(context and disagreement) from reviewed""").fetchone() == (
                         5806, 5806, 136, 406, 642, 0)
    assert db.sql("""select count(*) from (select c,left_id from reviewed union select c,right_id from reviewed)
                  """).fetchone() == (982,)
    print("Distinct supplier pairs", db.sql("select count(*) from (select distinct left_id,right_id from reviewed)").fetchone())
    coverage = []
    for i, name in enumerate([*ROOTS, "union"]):
        bit = 1 << i if i < 5 else 31
        n, pos = db.execute("select count(*),countif(right_to_left>0) from pairs where body_mask & ? != 0",
                            [bit]).fetchone()
        r, ctx, diff, hit, new, new_pos = db.execute("""
            select count(*),countif(context),countif(disagreement),countif(hops>0),
                   countif(batch='detour'),countif(batch='detour' and hops>0) from reviewed where mask & ? != 0
            """, [bit]).fetchone()
        coverage.append([name, n, r, ctx, diff, pos, hit, n-r, pos-hit, new, new_pos])
    write(out, "coverage", "root population read context disagreement positive read_positive missing missing_positive added added_positive",
          coverage)
    print("Combined", coverage[-1])


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run(*map(Path, sys.argv[1:]))
