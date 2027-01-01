"""After statement-solve.py, use the same arguments to count minima and certify root containment."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import pairwise, product
from pathlib import Path
import json
import math
import sys

from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from paths import ROOTS, connection


def assignments(options, needs, fee):
    # Union of all within-region requirements on individually optimal rows.
    idx = {g: i for i, g in enumerate(sorted(options))}
    links = [(idx[g], idx[t]) for g in idx for u in options[g] for t in needs[u]]
    assert all(i != j for i, j in links)
    i, j = zip(*links)
    graph = csr_matrix(([1] * len(i), (i, j)), shape=(len(idx), len(idx)))
    _, label = connected_components(graph, directed=True, connection="strong")
    parts = defaultdict(list)
    for g in idx:
        parts[label[idx[g]]].append(g)
    assert Counter(map(len, parts.values())) == {1: 67716, 2: 5}
    counts = Counter(map(len, options.values()))
    cartesian = math.prod(k**n for k, n in counts.items())
    exact, minimum, pairs = 1, 0, []
    for groups in sorted(parts.values()):
        if len(groups) == 1:
            (g,) = groups
            assert len({fee[u] for u in options[g]}) == 1
            exact *= len(options[g])
            minimum += fee[options[g][0]]
            continue
        g, h = groups
        costs = [fee[u] + fee[v] for u, v in product(options[g], options[h])
                 if not (h in needs[u] and g in needs[v])]
        best = min(costs)
        exact *= costs.count(best)
        minimum += best
        pairs.append(dict(classes=groups, possible_pairs=len(options[g])*len(options[h]),
                          acyclic=len(costs), minimum_pairs=costs.count(best), cost=best))
    assert Fraction(exact, cartesian) == Fraction(59, 320)
    assert 10**4382 <= exact < 10**4383
    return dict(choice_histogram=dict(sorted(counts.items())), coupled=pairs,
                fraction="59/320", digits=4383, minimum=minimum)


def forced_routes(db, members, group):
    prefixes = [[1484704, 1484703], [1484707, 1484703], [1484709],
                [1484723, 1484722], [1484728, 1484727]]
    common = [1484702, 1484701, 1388518, 1268099, 968294, 245509, 245508, 245507,
              245421, 245420, 242365, 241970, 241953, 241936]
    tails = [[241935], [241925, 241921, 241920, 241874]]
    roots = [db.execute("select id from k where name=?", [r]).fetchone()[0] for r in ROOTS]
    assert roots == [p[0] for p in prefixes]
    routes = [p + common + t for p, t in product(prefixes, tails)]
    assert [group[t[-1]] for t in tails] == [227088, 241874]
    # These are the only movable sources. The direct second-to-first edges
    # force the first member of each pair (the other choice creates a cycle).
    assert {u for path in routes for u in path[:-1] if u in group} == set(range(1484701, 1484705))
    for first in (1484701, 1484703):
        assert members[group[first]] == [first, first + 1]
    required = {edge for path in routes for edge in pairwise(path)} | {(1484718, 1484717)}
    assert {(1484702, 1484701), (1484704, 1484703)} <= required
    # Direct links are from the original kernel export. Check via, not just adjacency.
    sources = ",".join(map(str, sorted({u for u, v in required})))
    actual = db.sql(f"select src_id,dst_id from e where src_id in ({sources}) and via='value'")
    assert required <= set(actual.fetchall())
    return dict(prefixes=prefixes, common=common, tails=tails)


def run(inputs, base, out):
    db = connection(inputs)
    db.read_parquet(str(base / "paths.parquet")).create_view("paths")
    db.read_parquet(str(out / "plan-reach.parquet")).create_view("reach")
    db.read_parquet(str(out / "peers.parquet")).create_view("peers")
    db.read_csv(str(out / "plan.csv"), header=True).create_view("plan")
    rows = db.sql("""select id,cluster,region,rep,optimal,choices,needs,lines,mask
                     from plan join peers using(id,cluster) join paths using(id)
                     where nlevels=0 order by id""").fetchall()
    members, options, regions = defaultdict(list), defaultdict(list), defaultdict(set)
    needs, fee, group, mask, rep = {}, {}, {}, {}, {}
    for u, g, r, selected, optimal, choices, req, lines, old in rows:
        group[u], fee[u], mask[u] = g, lines, old
        needs[u] = set(map(int, (req or "").split()))
        members[g].append(u)
        regions[r].add(g)
        if optimal:
            options[g].append(u)
        if u == selected:
            rep[g] = u
    assert len(rows) == len(group) == 162606 and len(members) == len(rep) == 67726
    assert all(rep[g] == chosen and chosen in options[g] and len(options[g]) == choices
               for _, g, _, chosen, _, choices, *_ in rows)
    result = assignments(options, needs, fee)
    assert result["minimum"] == sum(fee[u] for u in rep.values()) == 1808906
    result["forced_routes"] = forced_routes(db, members, group)

    unions = {g: 0 for g in members}
    for u, g in group.items():
        unions[g] |= mask[u]
    exceptions = {u for g in options for u in options[g] if mask[u] != unions[g]}
    assert exceptions == {1484718, 1484725}
    swaps = {}
    for old in sorted(exceptions):
        g = group[old]
        assert options[g] == [old] and unions[g] == 31 and {g} in regions.values()
        assert all(not needs[u] for u in members[g])
        eligible = sorted((fee[u], u) for u in members[g] if mask[u] == 31)
        assert len(eligible) == 2 and eligible[0][0] < eligible[1][0]
        price, new = eligible[0]
        swaps[g] = dict(old=old, new=new, cost=fee[old], contained_cost=price)
    assert {g: s["new"] for g, s in swaps.items()} == {227088: 241935, 241874: 243715}
    result["swaps"] = swaps
    result["contained_minimum"] = result["minimum"] + sum(
        s["contained_cost"] - s["cost"] for s in swaps.values())
    assert result["contained_minimum"] == 1808913

    # The original masks are reachability masks from paths.py. Enlarging only
    # these three preserves inclusion on every unchanged edge and block hop.
    assert 1484717 not in group
    gained = [1484717, 1484718, 1484725]
    chosen = ",".join(map(str, gained))
    assert db.sql(f"""select count(*) from k where block in
        (select block from k where id in ({chosen}))""").fetchone() == (3,)
    assert db.sql(f"""select distinct src_id,dst_id from e join k on k.id=dst_id
        where src_id in ({chosen}) and thm_mask<>31""").fetchall() == [(1484718, 1484717)]
    assert db.sql("""select count(*),countif(mask<>thm_mask),countif((contained & ~mask)<>0)
        from paths join k using(id) join reach using(id)""").fetchone() == (1484733, 0, 0)
    growth = db.sql("""select id,name,mask,best_plan from paths join k using(id) join reach using(id)
                      where (best_plan & ~mask)<>0 order by id""").fetchall()
    assert [(i,m,n) for i,_,m,n in growth] == list(zip(gained, [8,8,16], [31]*3))
    result["forced_gains"] = [dict(id=i, name=name, before=m, after=n) for i,name,m,n in growth]
    (out / "forced.json").write_text(json.dumps(result, indent=2) + "\n")
    print(result["digits"], "digits,", result["fraction"], "of combinations, minima",
          result["minimum"], result["contained_minimum"])


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
