"""After statement-review.py, use the solver's three arguments. Certify anchor reach across plans."""
from collections import Counter, defaultdict, deque
from pathlib import Path
import csv
import sys

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order
from paths import ROOTS, connection, load_graph


def fixed_paths(g, roots, members, allowed):
    # Delete all movable value links except those of a forced representative.
    # Add only forced aliases. Every plan in this family contains this graph.
    cut = np.zeros(g.shape[0], bool)
    aliases = []
    for group, rows in members.items():
        candidates = allowed[group]
        assert candidates
        cut[rows] = True
        if len(candidates) == 1:
            u = candidates[0]
            cut[u] = False
            aliases.extend((v, u) for v in rows if v != u)
    flags = g.data.copy()
    for start in range(0, len(cut), 50000):
        end = min(len(cut), start + 50000)
        ix = np.repeat(cut[start:end], np.diff(g.indptr[start:end+1]))
        flags[g.indptr[start]:g.indptr[end]][ix] &= np.uint8(253)
    sub = csr_matrix((flags, g.indices, g.indptr), shape=g.shape, copy=True)
    sub.eliminate_zeros()
    sub += csr_matrix((np.full(len(aliases), 2, np.uint8), tuple(zip(*aliases))), shape=g.shape)
    mask = np.zeros(g.shape[0], np.uint8)
    for bit, root in enumerate(roots):
        mask[breadth_first_order(sub, root, return_predecessors=False)] |= 1 << bit
    return mask


def reverse(rg, target, roots, members, owner, options):
    # A marked vertex reaches the target for every plan. An original edge
    # from a movable proof suffices if that proof is used as representative.
    # When every candidate has this property the entire class is marked.
    reached, queue, seen, ready = {target}, deque([target]), set(), Counter()
    while queue:
        v = queue.popleft()
        for u in rg.indices[rg.indptr[v]:rg.indptr[v+1]].tolist():
            if u in seen:
                continue
            seen.add(u)
            if u in owner:
                group = owner[u]
                if u not in options[group]:
                    continue
                ready[group] += 1
                if ready[group] < len(options[group]):
                    continue
                additions = members[group]
            else:
                additions = [u]
            for w in additions:
                if w not in reached:
                    reached.add(w)
                    queue.append(w)
    return sum(1 << j for j, r in enumerate(roots) if r in reached)


def run(inputs, base, out):
    db = connection(inputs)
    db.read_parquet(str(base / "paths.parquet")).create_view("paths")
    db.read_parquet(str(out / "reach.parquet")).create_view("reach")
    db.read_parquet(str(out / "plan-reach.parquet")).create_view("best")
    db.read_csv(str(out / "plan.csv"), header=True).create_view("plan")
    roots = [db.execute("select id from k where name=?", [r]).fetchone()[0] for r in ROOTS]
    with (out / "statement-anchors.csv").open() as f:
        records = [r for r in csv.DictReader(f) if r["kernel"]]
    assert Counter(r["pool"] for r in records) == dict(release=224, checks=109, wider=14)
    ids = sorted({int(r["kernel"]) for r in records})
    assert len(ids) == 183
    meta = db.sql("""select id,first_rep,best_plan from paths join reach using(id)
                     join best using(id) order by id""").fetchnumpy()
    assert np.array_equal(meta["id"], np.arange(1484733))
    members, owner = defaultdict(list), {}
    options = {k: defaultdict(list) for k in ("feasible", "minimum")}
    for u, group, admitted, optimal in db.sql("select id,cluster,admitted,optimal from plan").fetchall():
        owner[u] = group
        members[group].append(u)
        if admitted:
            options["feasible"][group].append(u)
        if optimal:
            assert admitted
            options["minimum"][group].append(u)
    assert (len(owner), len(members)) == (162606, 67726)
    focus = [r for r in records if (r["pool"]=="release" and r["id"] in {"G08","G13","G14","G17","G31"})
             or (r["pool"]=="checks" and r["id"] in {"J09","J12","J14","J16","J18","J20"})]
    assert Counter(r["pool"] for r in focus) == dict(release=10, checks=41)
    assert len({r["kernel"] for r in focus}) == 36
    assert all(r["first_rep"] == r["best_plan"] == "31" for r in focus)
    assert all(r["first_rep"] == r["contained"] for r in records)
    g = load_graph(db, len(meta["id"]))[0]
    fixed = {k: fixed_paths(g, roots, members, opts) for k, opts in options.items()}
    rg = g.tocsc()
    del g
    masks = {}
    for key, sample in [("feasible", "first_rep"), ("minimum", "best_plan")]:
        lower = {i: int(fixed[key][i]) for i in ids}
        # A missing root in one actual assignment disproves universality.
        upper = {i: int(meta[sample][i]) for i in ids}
        extra = sorted(i for i in ids if lower[i] != upper[i])
        for i in extra:
            lower[i] |= reverse(rg, i, roots, members, owner, options[key])
        assert lower == upper  # exact on this set of addresses, not a general completeness claim
        assert sum(m == 31 for m in lower.values()) == (171 if key == "feasible" else 173)
        masks[key] = lower
        print(key, "reverse checks", extra, "universally reached from all five",
              Counter(r["pool"] for r in records if lower[int(r["kernel"])] == 31))
    rows = []
    for r in records:
        i = int(r["kernel"])
        row = {k: r[k] for k in ("pool", "id", "location", "kernel")}
        for key, sample in [("feasible", "first_rep"), ("minimum", "best_plan")]:
            assert masks[key][i] == int(r[sample])
            row[key + "_fixed"] = int(fixed[key][i])
            row[key + "_mask"] = masks[key][i]
            row[key + "_all_five"] = masks[key][i] == 31
        rows.append(row)
    with (out / "universal.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
