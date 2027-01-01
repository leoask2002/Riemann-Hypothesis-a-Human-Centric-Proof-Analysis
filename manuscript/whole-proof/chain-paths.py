"""Trace value references alone, restricted for reporting by cited release lines."""
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import breadth_first_order

from paths import ROOTS, connection

HERE = Path(__file__).resolve().parent
PIN = "https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/"


def ranges():
    with (HERE / "receipts/chain-pins.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            if row["url"].startswith(PIN):
                path, span = row["url"][len(PIN):].split("#L")
                a, *b = map(int, span.split("-L"))
                yield path, a, (b or [a])[0]


def write(out, name, rows):
    with (out / ("chain-" + name + ".csv")).open("w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def main(folder, out):
    out.mkdir(exist_ok=True, parents=True)
    db = connection(folder)
    db.execute("create table cited(file varchar, lo int, hi int)")
    db.executemany("insert into cited values (?,?,?)", sorted(set(ranges())))
    heads = db.execute("""select distinct id,name,kind,file,start_line,end_line,thm_mask from k join cited using(file)
                          where start_line between lo and hi and aux_rule='self'
                          and kind in ('def','theorem') order by id""").fetchall()
    ids = np.array([h[0] for h in heads])
    assert len(ids) and len(set(ids)) == len(ids)
    masks = db.execute("select id,thm_mask from k order by id").fetchnumpy()
    n = len(masks["id"])
    assert np.array_equal(masks["id"], np.arange(n))
    edges = db.execute("select src_id::int x,dst_id::int y from e where via='value'").fetchnumpy()
    graph = coo_matrix((np.ones(len(edges["x"]), np.uint8), (edges["x"], edges["y"])), shape=(n,n)).tocsr()
    graph.sort_indices()
    assert graph.nnz == len(edges["x"])
    del edges
    print(len(heads), "cited declaration starts,", graph.nnz, "value edges")
    body = np.zeros(n, np.uint8)
    totals = [["bit", "root", "all_full", "all_value", "cited_full", "cited_value"]]
    steps = [["bit", "declaration_id", "depth", "shortest_chain_of_ids"]]
    depths = []
    for i, name in enumerate(ROOTS):
        bit = 1 << i
        [(root,)] = db.execute("select id from k where name=?", [name]).fetchall()
        order, parent = breadth_first_order(graph, root, directed=True)
        body[order] |= bit
        full = masks["thm_mask"] & bit != 0
        assert full[order].all()
        d = []
        for node in ids:
            if not body[node] & bit:
                d.append("")
                continue
            chain = [node]
            while chain[-1] != root:
                child = chain[-1]
                previous = parent[child]
                assert previous >= 0 and graph[previous, child] == 1
                chain.append(previous)
            d.append(len(chain)-1)
            steps.append([bit, node, d[-1], " ".join(map(str, reversed(chain)))])
        depths.append(d)
        totals.append([bit, name, full.sum(), len(order), full[ids].sum(), sum(x != "" for x in d)])
    for bit, name, hit in [(0,"at_least_one",lambda x: x != 0),(31,"all_five",lambda x: x == 31)]:
        full, value = hit(masks["thm_mask"]), hit(body)
        totals.append([bit, name, full.sum(), value.sum(), full[ids].sum(), value[ids].sum()])
    rows = [["id","name","kind","file","start","end","full_mask","value_mask",*[f"depth_{1<<i}" for i in range(5)]]]
    for h, d in zip(heads, zip(*depths), strict=True):
        rows.append([*h, body[h[0]], *d])
    # A root reaching both declarations separately does not suffice for a use.
    # Locate the innermost *self* theorem/definition containing the entire span.
    def owner(url):
        assert url.startswith(PIN)
        file, span = url[len(PIN):].split("#L")
        lo, hi = map(int, span.split("-L"))
        candidates = [i for i, _, _, f, a, b, _ in heads if f == file and a <= lo and b >= hi]
        assert len(candidates) == 1, (url, candidates)
        return candidates[0]

    uses = [["row", "id", "target_id", "consumer_id", "direct_value", "roots_via_consumer"]]
    with (HERE / "historical-twenty-one-uses.csv").open(newline="") as f:
        for ix, row in enumerate(csv.DictReader(f), 1):
            src, dst = owner(row["consumer"]), owner(row["target"])
            assert src != dst and graph[src, dst] == 1 and body[src] == 31
            uses.append([ix, row["id"], dst, src, 1, body[src]])
    write(out, "uses", uses)
    write(out, "heads", rows)
    write(out, "totals", totals)
    write(out, "paths", steps)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
