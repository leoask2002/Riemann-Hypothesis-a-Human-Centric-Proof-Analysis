"""Independent traversal of Shore v0.2.1 kernel references with block membership."""
import argparse
import hashlib
import json
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import breadth_first_order

ROOTS = ("riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
         "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive")
HASHES = {
    "constants.parquet": "ba43068ff85ee20b3e8aa11f9437dc7976233a0bf56937d0553e4fe487aa132a",
    "edges.parquet": "423a8dfe2150b5a5937679a5822f1477b7d10f241702afc6abd254813203aaae",
    "decls.csv.gz": "bdfeae289f2db8b279816439049f26ba69ec993af2bab3b30d53340fe02493b9",
}


def check(path, expected):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
            raise ValueError(f"Unexpected digest for {path}")


def connection(inputs):
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    db = duckdb.connect()
    db.execute("set threads=3; set memory_limit='4GB'")
    for table, name in (("k", "constants.parquet"), ("e", "edges.parquet")):
        check(inputs / name, HASHES[name])
        db.read_parquet(str(inputs / name)).create_view(table)
    return db


def traverse(graph, root):
    # A predecessor is the consumer one step nearer this particular export.
    order, parent = breadth_first_order(graph, root, directed=True)
    parent[parent < 0] = -1
    depth = np.full(graph.shape[0], -1, dtype=np.int32)
    depth[root] = 0
    for node in order[1:]:
        depth[node] = depth[parent[node]] + 1
    assert (depth >= 0).sum() == len(order)
    via = np.zeros(len(depth), dtype=np.uint8)
    used = order[1:]
    via[used] = np.asarray(graph[parent[used], used]).ravel()
    assert np.all(via[used]) and np.all(depth[parent[used]] == depth[used] - 1)
    return depth, parent, via


def load_graph(db, n):
    # A block contributes one symmetric hop between each two different members.
    blk = db.execute("""select a.id::int x, b.id::int y from k a join k b using(block)
                        where a.id <> b.id""").fetchnumpy()
    size = db.execute("select count(*) from e").fetchone()[0]
    total = size + len(blk['x'])
    print("References and directed block steps", size, total - size, flush=True)
    x = np.empty(total, np.int32)
    y = np.empty(total, np.int32)
    z = np.empty(total, np.uint8)
    pos = 0
    cur = db.execute("""select src_id::int x, dst_id::int y, case via
                    when 'type' then 1 when 'value' then 2 when 'lit' then 4
                    when 'quot' then 8 else error('unknown via') end::utinyint z from e""")
    while len(df := cur.fetch_df_chunk(512)):
        end = pos + len(df)
        x[pos:end], y[pos:end], z[pos:end] = df.x, df.y, df.z
        pos = end
    assert pos == size
    x[pos:], y[pos:], z[pos:] = blk["x"], blk["y"], 16
    # The dataset has one occurrence per (consumer, prerequisite, via).
    # Assert that summing flags for coinciding pairs preserves their total bit count.
    graph = coo_matrix((z, (x, y)), shape=(n, n)).tocsr()
    popcount = np.array([i.bit_count() for i in range(256)], dtype=np.uint8)
    assert popcount[graph.data].sum() == total and graph.data.max() < 32
    return graph, size, total - size


def main(inputs, out):
    db = connection(inputs)
    out.mkdir(parents=True, exist_ok=True)
    meta = db.execute("select id,depth,thm_mask from k order by id").fetchnumpy()
    n = len(meta["id"])
    assert np.array_equal(meta["id"], np.arange(n))
    graph, size, block = load_graph(db, n)
    mask = np.zeros(n, np.uint8)
    minimum = np.full(n, n, np.int32)
    emitted = {"id": meta["id"]}
    report = {"constants": n, "references": size, "block_steps": block,
              "pairs_including_blocks": graph.nnz, "roots": {}}
    for index, name in enumerate(ROOTS):
        [(root,)] = db.execute("select id from k where name=?", [name]).fetchall()
        depth, parent, via = traverse(graph, root)
        hit = depth >= 0
        mask[hit] |= 1 << index
        minimum[hit] = np.minimum(minimum[hit], depth[hit])
        for key, data in [("depth", depth), ("consumer", parent), ("via", via)]:
            emitted[f"{key}_{1 << index}"] = data
        report["roots"][name] = {"id": root, "constants": int(hit.sum()),
                                 "max_distance": int(depth.max())}
        print(name, report["roots"][name], flush=True)
    minimum[minimum == n] = -1
    assert np.array_equal(mask, meta["thm_mask"])
    assert np.array_equal(minimum, meta["depth"])
    report.update(reached=int((mask > 0).sum()), common=int((mask == 31).sum()),
                  mask_mismatches=0, minimum_depth_mismatches=0)
    emitted.update(mask=mask, min_distance=minimum)
    db.register("paths", pd.DataFrame(emitted))
    db.sql("select * from paths order by id").write_parquet(str(out / "paths.parquet"),
                                                           compression="zstd")
    (out / "paths.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", type=Path)
    p.add_argument("out", type=Path)
    a = p.parse_args()
    main(a.inputs, a.out)
