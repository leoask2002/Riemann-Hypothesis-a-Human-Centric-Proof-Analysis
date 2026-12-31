"""Check recorded anchor-to-consumer relations on uncollapsed kernel constants."""
from collections import Counter, defaultdict
from pathlib import Path
import argparse
import csv
import json

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import breadth_first_order

from paths import ROOTS, connection

PRIORITY = set("G31 G08 G13 G14 G17 J09 J12 J14 J16 J18 J20".split())


def read(path):
    with path.open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with path.open("w", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def references(db):
    # Consumer -> prerequisite in the raw data. Deliberately exclude implicit
    # block membership and imports from this local, directed reference test.
    part = db.execute("""select src_id::integer c, dst_id::integer p,
                case e.via when 'type' then 1 when 'value' then 2 else 0 end::utinyint v
              from e join k a on src_id=a.id join k b on dst_id=b.id
              where a.origin='project' and b.origin='project'""").fetchnumpy()
    keep = (part["c"] != part["p"]) & (part["v"] > 0)
    n = db.execute("select count(*) from k").fetchone()[0]
    m = coo_matrix((part["v"][keep], (part["c"][keep], part["p"][keep])), shape=(n, n)).tocsr()
    assert m.data.max() == 3 and (m.data == 3).sum() + m.nnz == keep.sum()
    return m


def flipped(m, only_values):
    rev = m.T.tocsr()
    if only_values:
        rev.data &= 2
        rev.eliminate_zeros()
    rev.sort_indices()
    return rev.astype(float)


def users(graph, start):
    order, back = breadth_first_order(graph, start, directed=True)
    dist, link = {start: 0}, {}
    for u in order[1:]:
        v = int(back[u])
        dist[int(u)] = dist[v]+1
        link[int(u)] = v
    return dist, link


def path(u, link):
    steps = [u]
    while u in link:
        u = link[u]
        steps.append(u)
    return steps[::-1]


def relation(u, v, cache):
    if u == v:
        return "same", [u], [v], [u]
    a, prev_a = cache[u]
    b, prev_b = cache[v]
    if v in a:
        return ("direct" if a[v] == 1 else "forward"), path(v, prev_a), [v], [v]
    if u in b:
        return ("reverse_direct" if b[u] == 1 else "reverse"), [u], path(u, prev_b), [u]
    common = a.keys() & b.keys()
    if not common:
        return "separate", [], [], []
    # Preserve all ties. Report an example minimizing total distance, then
    # the longer leg, then kernel ID. Other consumers can play different roles.
    cost = lambda w: (a[w]+b[w], max(a[w], b[w]))
    low = min(map(cost, common))
    best = sorted(w for w in common if cost(w) == low)
    return "converge", path(best[0], prev_a), path(best[0], prev_b), best


def trace(m, nodes):
    return {"ids": nodes, "masks": [int(m[y, x]) for x,y in zip(nodes,nodes[1:])]}


def relations(m, anchors, hist, out):
    results, details, seen = [], {}, set()
    summary = {}
    for restrict in (False, True):
        label = "value" if restrict else "type_or_value"
        graph = flipped(m, restrict)
        cache = {u: users(graph, u) for u in sorted(set(anchors.values()))}
        print(label, "reachable anchor-user pairs including self", sum(len(a) for a,_ in cache.values()))
        totals = defaultdict(Counter)
        tested, different = 0, []
        for r in hist:
            if r["population"] == "wider":
                continue
            key = r["id"]
            aa, bb = (sorted(set(int(n) for n in r[side+"_ids"].split()))
                      for side in ("left","right"))
            for a in aa:
                for b in bb:
                    u, v = anchors[a], anchors[b]
                    rel, leg1, leg2, ties = relation(u, v, cache)
                    direct = int(m[v, u])
                    if r["direct_pair_mask"] and not restrict:
                        tested += 1
                        if direct != int(r["direct_pair_mask"]):
                            different.append(key)
                    totals[r["population"]][rel] += 1
                    t1, t2 = trace(m, leg1), trace(m, leg2)
                    for t in (t1,t2):
                        assert all(w & (2 if restrict else 3) for w in t["masks"])
                    row = dict(id=key, population=r["population"], left=a, right=b,
                               left_kernel=u, right_kernel=v, test=label, relation=rel,
                               original_direct=r["direct_pair_mask"], raw_direct_mask=direct,
                               left_hops=len(leg1)-1, right_hops=len(leg2)-1,
                               meeting=ties[0] if ties else "", tied_meetings=" ".join(map(str,ties)))
                    results.append(row)
                    details[f"{key}/{a}/{b}/{label}"] = dict(left=t1, right=t2, meetings=ties)
                    seen.update(leg1 + leg2 + ties + [u,v])
        summary[label] = {key:dict(sorted(rec.items())) for key,rec in sorted(totals.items())}
        if not restrict:
            assert tested == 63
            summary.update(direct_labels=tested, different_direct_masks=different)
        del graph, cache
    assert {r["id"] for r in results} == {r["id"] for r in hist if r["population"] != "wider"}
    write(out / "connections.csv", results)
    (out / "legs.json").write_text(json.dumps(details, sort_keys=True, indent=1)+"\n")
    return seen, summary


def cuts(m, db, anchors, hist, out):
    # Replicate only the reference-pair deletion question, on this different
    # graph. Removing whole anchor vertices would erase allChi and trivialize it.
    ids = dict(db.execute("select name,id from k where name in (select unnest(?))", [list(ROOTS)]).fetchall())
    root_ids = [ids[t] for t in ROOTS]
    old = [(r["id"], anchors[int(r["left_ids"])], anchors[int(r["right_ids"])])
           for r in hist if r["direct_pair_mask"]]
    rows = []
    masks = {}
    for label, chosen in [
            ("uncut", []), ("earlier_58", [v for v in old if v[0][0] != "R"]),
            ("operations", [v for v in old if v[0] != "G07"]),
            ("all_63", old), ("priority_five", [v for v in old if v[0] in PRIORITY])]:
        edges = sorted(set((b,a) for _,a,b in chosen))
        g = m.copy()
        present = 0
        for b,a in edges:
            if g[b,a]:
                g[b,a] = 0
                present += 1
        g.eliminate_zeros()
        g = g.astype(float)
        mask = np.zeros(g.shape[0], np.uint8)
        root_counts = {}
        for i, root in enumerate(root_ids):
            reached = breadth_first_order(g, root, return_predecessors=False)
            mask[reached] |= 1 << i
            root_counts["root_"+str(1 << i)] = len(reached)
        masks[label] = mask
        assert not np.any(mask & ~masks["uncut"])
        rows.append(dict(test=label, labels=len(chosen), pairs=len(edges), present=present,
                         project_constants=int((mask!=0).sum()), common=int((mask==31).sum()),
                         lost=int(((mask==0)&(masks["uncut"]>0)).sum()), **root_counts))
    write(out/"cuts.csv", rows)
    import pandas as pd
    db.register("cut_masks",pd.DataFrame({"id": np.arange(m.shape[0], dtype=np.int32), **masks}))
    db.sql("""select c.* from cut_masks c join k using(id) where origin='project'
              order by c.id""").write_parquet(str(out/"cuts.parquet"), compression="zstd")
    return rows


def main(inputs, base, out):
    db = connection(inputs)
    db.read_parquet(str(base/"declarations.parquet")).create_view("x")
    out.mkdir(exist_ok=True, parents=True)
    ah = read(base/"anchor-spans.csv")
    anchors = {int(r["declaration_id"]): int(r["main_id"]) for r in ah}
    assert len(ah) == 224 and len(anchors) == len(set(anchors.values())) == 157
    assert db.execute("""select count(*) from x join k on x.main_id=k.id
                         where k.name=x.decl and declaration_id in (select unnest(?))""",
                      [list(anchors)]).fetchone()[0] == len(anchors)
    hist = read(base/"history.csv")
    m = references(db)
    print("Direct distinct internal pairs",m.nnz,flush=True)
    seen, summary = relations(m,anchors,hist,out)
    db.execute("create table seen as select unnest(?) as id", [sorted(seen)])
    db.sql("""select k.id,k.name,k.kind,k.aux_rule,k.shared_aux,k.decl,k.file,k.start_line,
                     k.end_line,k.thm_mask,x.declaration_id as matched_owner
              from seen join k using(id) left join x on k.decl=x.decl order by k.id"""
           ).write_csv(str(out/"leg-nodes.csv"),header=True)
    summary.update(nodes_shown=len(seen),internal_pairs=int(m.nnz),cuts=cuts(m,db,anchors,hist,out))
    (out/"connections.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(summary)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("inputs","base","out"):
        p.add_argument(name,type=Path)
    a=p.parse_args()
    main(a.inputs,a.base,a.out)
