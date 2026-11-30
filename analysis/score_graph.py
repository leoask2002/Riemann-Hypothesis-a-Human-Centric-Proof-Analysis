"""Rank downstream use on a directed, typed declaration graph.

Input headers: nodes = id, name, file, line, kind (optional additional columns);
edges = prerequisite_id, consumer_id, kind (type or value). Tab separated.
The output SQLite database is a complete census, including isolated nodes.
"""

import argparse
import csv
import gzip
import hashlib
import json
import sqlite3
import time
from pathlib import Path

import numpy as np
import pandas as pd

from fields import classify


def open_text(path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8", newline="")
    return path.open(encoding="utf-8", newline="")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def load_nodes(db, path):
    """Store metadata once, retaining zero-degree nodes and input IDs."""
    db.execute("""CREATE TABLE nodes(
        id INTEGER PRIMARY KEY, name TEXT, file TEXT, line INTEGER, kind TEXT,
        fields TEXT, section TEXT, is_theorem INTEGER)""")
    fields_cache = {}
    first_id = None
    expected = None
    rows = []
    with open_text(path) as stream:
        for n in csv.DictReader(stream, delimiter="\t"):
            idx = int(n["id"])
            if first_id is None:
                first_id = expected = idx
            if idx != expected:
                raise ValueError("Node IDs must be contiguous and sorted")
            expected += 1
            file = n["file"]
            parts = file.replace("\\", "/").removeprefix("lean/").removeprefix("src/").split("/")
            section = "/".join(parts[:2]) if len(parts) > 2 else parts[0].removesuffix(".lean")
            if file not in fields_cache:
                field_path = file if file.startswith("lean/src/") else "lean/src/"+file.removeprefix("src/")
                fields_cache[file] = json.dumps(classify(field_path), ensure_ascii=False, sort_keys=True)
            kind = n["kind"].lower()
            rows.append((idx-first_id, n["name"], file, int(n["line"] or 0),
                         kind, fields_cache[file], section, int(kind in {"theorem", "thm", "lemma"})))
            if len(rows) >= 10000:
                db.executemany("INSERT INTO nodes VALUES (?,?,?,?,?,?,?,?)", rows)
                rows.clear()
    db.executemany("INSERT INTO nodes VALUES (?,?,?,?,?,?,?,?)", rows)
    db.execute("CREATE INDEX names ON nodes(name)")
    db.commit()
    if first_id is None:
        raise ValueError("Empty node inventory")
    return first_id, expected-first_id


def adjacency(path, first, size):
    blocks = []
    self_rows = 0
    typed_total = 0
    if size * size * 4 >= 2**64:
        raise OverflowError("Too many nodes for packed edge keys")
    for chunk in pd.read_csv(path, sep="\t", chunksize=500000, keep_default_na=False):
        u = chunk["prerequisite_id"].to_numpy(dtype=np.int64)-first
        v = chunk["consumer_id"].to_numpy(dtype=np.int64)-first
        kinds = chunk["kind"].map({"type": 1, "value": 2})
        if kinds.isna().any() or u.min()<0 or v.min()<0 or max(u.max(),v.max())>=size:
            raise ValueError("Invalid edge endpoint or kind")
        typed_total += len(chunk)
        keep = u != v
        self_rows += int((~keep).sum())
        packed = (u[keep].astype(np.uint64)*size+v[keep].astype(np.uint64))*4
        blocks.append(packed+kinds.to_numpy(dtype=np.uint64)[keep])
    if not blocks:
        return np.zeros(size+1, dtype=np.int64), np.array([], dtype=np.int32), np.array([], dtype=np.uint8), 0, 0
    keys = np.concatenate(blocks)
    del blocks
    keys.sort()
    pairs = keys >> 2
    starts = np.flatnonzero(np.r_[True, pairs[1:] != pairs[:-1]]) if len(keys) else np.array([], dtype=np.intp)
    mask = np.bitwise_or.reduceat((keys & 3).astype(np.uint8), starts)
    unique = pairs[starts]
    counts = np.bincount((unique // size).astype(np.int64), minlength=size)
    offsets = np.r_[0, np.cumsum(counts)]
    return offsets, (unique % size).astype(np.int32), mask, typed_total, self_rows


def reduce_neighbors(offsets, values):
    """Sum one value per edge within each source's neighborhood."""
    active = np.flatnonzero(np.diff(offsets))
    result = np.zeros(len(offsets)-1, dtype=np.int64)
    if len(active):
        result[active] = np.add.reduceat(values, offsets[active], dtype=np.int64)
    return result


def scores(offsets, dest, mask, theorem):
    w1 = np.diff(offsets)
    cols = {"direct":w1,
            "type_users":reduce_neighbors(offsets, (mask & 1) != 0),
            "body_users":reduce_neighbors(offsets, (mask & 2) != 0),
            "theorem_users":reduce_neighbors(offsets, theorem[dest])}
    prev = w1
    for order in range(2, 5):
        if int(w1.max()) * int(prev.max()) >= 2**63:
            raise OverflowError("64-bit walk-count bound exceeded")
        prev = reduce_neighbors(offsets, prev[dest])
        cols[f"w{order}"] = prev
    if int(cols["w2"].max())+int(cols["w3"].max()) >= 2**63:
        raise OverflowError("64-bit mixed-order bound exceeded")
    cols["mixed23"] = cols["w2"]+cols["w3"]
    if int(cols["w3"].max())+int(cols["w4"].max()) >= 2**63:
        raise OverflowError("64-bit mixed 3+4 bound exceeded")
    cols["mixed34"] = cols["w3"]+cols["w4"]
    # Integer fraction of other graph nodes with a strictly smaller count.
    # Ties receive the same score; inactive nodes receive zero.
    lower = sum(np.searchsorted(np.sort(cols[k]), cols[k], side="left")
                for k in ("direct","w2","w3"))
    cols["heat_milli"] = (100000*lower)//(3*max(1,len(w1)-1))
    return cols


def prerequisite_pagerank(offsets, dest, damping=.85, tolerance=1e-10):
    """PageRank on the consumer-to-prerequisite graph, with uniform restart."""
    n=len(offsets)-1
    active=np.flatnonzero(np.diff(offsets))
    counts=np.bincount(dest,minlength=n)
    no_premises=counts==0
    divisors=np.maximum(counts,1)
    rank=np.full(n,1/n)
    for iteration in range(1,201):
        base=(1-damping+damping*rank[no_premises].sum())/n
        nxt=np.full(n,base)
        if len(active):
            flow=(rank/divisors)[dest]
            nxt[active]+=damping*np.add.reduceat(flow,offsets[active])
        residual=float(np.abs(nxt-rank).sum())
        rank=nxt
        if residual<tolerance:
            if not np.isclose(rank.sum(),1.,rtol=0,atol=1e-11):
                raise ArithmeticError("PageRank mass not conserved")
            return rank,iteration,residual
    raise ArithmeticError("PageRank did not converge")


def shortest_shells(offsets, dest, node, horizon=3):
    seen = np.zeros(len(offsets)-1, dtype=np.bool_)
    seen[node] = True
    frontier = np.array([node])
    levels = []
    for _ in range(horizon):
        candidates = [dest[offsets[i]:offsets[i+1]] for i in frontier if offsets[i+1]>offsets[i]]
        if candidates:
            ids = np.unique(np.concatenate(candidates))
            frontier = ids[~seen[ids]]
            seen[frontier] = True
        else:
            frontier = np.array([], dtype=np.int32)
        levels.append(len(frontier))
    return levels


TARGETS = ("riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
           "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive")


def target_closures(db, offsets, dest):
    """Breadth-first traversal of the transpose, preserving shortest target distance."""
    n = len(offsets)-1
    reverse_dest = np.repeat(np.arange(n, dtype=np.int32), np.diff(offsets))[np.argsort(dest, kind="stable")]
    reverse_offsets = np.r_[0, np.cumsum(np.bincount(dest,minlength=n))]
    bits = np.zeros(n, dtype=np.uint8)
    min_distance = np.full(n, -1, dtype=np.int32)
    summaries = {}
    for position, target in enumerate(TARGETS):
        rows = list(db.execute("SELECT id FROM nodes WHERE name=?",(target,)))
        if len(rows) != 1:
            summaries[target] = {"matching_nodes":len(rows)}
            continue
        visited = np.zeros(n,dtype=np.bool_)
        frontier = np.array([rows[0][0]],dtype=np.int32)
        level = 0
        while len(frontier):
            visited[frontier] = True
            unset = (min_distance[frontier]<0) | (min_distance[frontier]>level)
            min_distance[frontier[unset]] = level
            starts = reverse_offsets[frontier]
            lengths = reverse_offsets[frontier+1]-starts
            total = int(lengths.sum())
            if not total:
                break
            at = np.r_[0, np.cumsum(lengths)[:-1]]
            positions = np.arange(total) + np.repeat(starts-at,lengths)
            candidates = np.unique(reverse_dest[positions])
            frontier = candidates[~visited[candidates]]
            if len(frontier):
                level += 1
        bits[visited] |= 1 << position
        summaries[target] = {"matching_nodes":1,"inclusive_nodes":int(visited.sum()),"max_shortest_distance":level}
    return bits,min_distance,summaries


def run(nodes, edges, out, leaders):
    out.mkdir(parents=True, exist_ok=True)
    dbpath = out/"rankings.sqlite"
    if dbpath.exists():
        raise FileExistsError(f"Choose a new output directory: {dbpath}")
    start = time.monotonic()
    db = sqlite3.connect(dbpath)
    db.execute("PRAGMA journal_mode=MEMORY")
    first, size = load_nodes(db, nodes)
    off, dest, mask, typed, self_rows = adjacency(edges, first, size)
    np.save(out/"offsets.npy",off)
    np.save(out/"dest.npy",dest)
    np.save(out/"edge_kind_mask.npy",mask)
    th = np.fromiter((r[0] for r in db.execute("SELECT is_theorem FROM nodes ORDER BY id")),dtype=np.uint8,count=size)
    cols = scores(off,dest,mask,th)
    assert int(cols["direct"].sum()) == len(dest)
    bits,distance,closures = target_closures(db,off,dest)
    cols["target_mask"] = bits
    cols["target_distance"] = distance
    rank,pr_iterations,pr_residual = prerequisite_pagerank(off,dest)
    db.execute("CREATE TABLE attention(id INTEGER PRIMARY KEY, probability REAL NOT NULL)")
    db.executemany("INSERT INTO attention VALUES(?,?)",enumerate(rank.tolist()))
    db.execute("CREATE INDEX attention_rank ON attention(probability DESC, id)")
    cols_sql = ", ".join(k+" INTEGER NOT NULL" for k in cols)
    db.execute(f"CREATE TABLE scores(id INTEGER PRIMARY KEY, {cols_sql})")
    marks = ",".join("?" for _ in range(1+len(cols)))
    for i in range(0,size,10000):
        stop = min(size, i+10000)
        block = np.column_stack((np.arange(i,stop), *(v[i:stop] for v in cols.values())))
        db.executemany(f"INSERT INTO scores VALUES ({marks})",block.tolist())
    db.execute("CREATE VIEW ranked AS SELECT n.*, s.direct,s.type_users,s.body_users,s.theorem_users,s.w2,s.w3,s.w4,s.mixed23,s.mixed34,s.heat_milli/1000.0 AS heat,s.target_mask,s.target_distance,a.probability*1000000 AS pagerank_ppm FROM nodes n JOIN scores s USING(id) JOIN attention a USING(id)")
    # Select the union of leaders for each order, globally and among theorem nodes.
    ids = set()
    for col in ["direct","w2","w3","w4","mixed23","mixed34","heat_milli"]:
        db.execute(f"CREATE INDEX idx_{col} ON scores({col} DESC, id)")
        for where in ["","WHERE n.is_theorem=1"]:
            query=f"SELECT s.id FROM scores s JOIN nodes n USING(id) {where} ORDER BY s.{col} DESC, s.id LIMIT ?"
            ids.update(r[0] for r in db.execute(query,(leaders,)))
    for where in ["","WHERE n.is_theorem=1"]:
        q=f"SELECT a.id FROM attention a JOIN nodes n USING(id) {where} ORDER BY a.probability DESC,a.id LIMIT ?"
        ids.update(r[0] for r in db.execute(q,(leaders,)))
    for target in TARGETS:
        ids.update(r[0] for r in db.execute("SELECT id FROM nodes WHERE name=?",(target,)))
    db.execute("CREATE TABLE distinct_shells(id INTEGER PRIMARY KEY, shell1 INTEGER, shell2 INTEGER, shell3 INTEGER)")
    for i in sorted(ids):
        levels = shortest_shells(off,dest,i)
        assert levels[0] == int(cols["direct"][i])
        db.execute("INSERT INTO distinct_shells VALUES(?,?,?,?)",(i,*levels))
    db.execute("""CREATE TABLE edges(
        prerequisite INTEGER, consumer INTEGER, kind_mask INTEGER,
        PRIMARY KEY(prerequisite,consumer)) WITHOUT ROWID""")
    for first_edge in range(0,len(dest),50000):
        end = min(first_edge+50000,len(dest))
        idx = np.arange(first_edge,end)
        source_ids = np.searchsorted(off,idx,side="right")-1
        block = np.column_stack((source_ids,dest[first_edge:end],mask[first_edge:end]))
        db.executemany("INSERT INTO edges VALUES(?,?,?)",block.tolist())
    db.execute("CREATE INDEX edges_consumer ON edges(consumer,prerequisite)")
    db.execute("CREATE TABLE target_key(bit INTEGER PRIMARY KEY, name TEXT)")
    db.executemany("INSERT INTO target_key VALUES(?,?)",[(1<<i,n) for i,n in enumerate(TARGETS)])
    db.commit()
    names = list(csv_fields(db.execute("SELECT * FROM ranked LIMIT 0")))
    with gzip.open(out/"all-rankings.tsv.gz","wt",encoding="utf-8",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(names)
        w.writerows(db.execute("SELECT * FROM ranked ORDER BY id"))
    for name, query in {
        "leaders":"SELECT r.*,d.shell1,d.shell2,d.shell3 FROM ranked r JOIN distinct_shells d USING(id) ORDER BY heat DESC,name,file,line,id",
        "sections":"SELECT section,count(*) AS nodes,sum(is_theorem) AS theorems,sum(direct) AS direct,sum(w2) AS w2,sum(w3) AS w3,round(avg(heat),3) AS mean_heat,max(heat) AS peak_heat FROM ranked GROUP BY section ORDER BY direct DESC,section"
    }.items():
        cur=db.execute(query)
        with (out/(name+".csv")).open("w",encoding="utf-8",newline="") as f:
            w=csv.writer(f);w.writerow(csv_fields(cur));w.writerows(cur)
    d={"nodes":size,"theorem_nodes":int(th.sum()),"isolated_from_users":int((cols['direct']==0).sum()),
       "input_typed_rows":typed,"discarded_self_rows":self_rows,"unique_links":len(dest),
       "type_only":int((mask==1).sum()),"value_only":int((mask==2).sum()),"both":int((mask==3).sum()),
       "walk_totals":{k:sum(int(v)*int(n) for v,n in zip(*np.unique(cols[k],return_counts=True))) for k in ["direct","w2","w3","w4"]},
       "target_closures":closures,"in_any_target_cone":int((bits!=0).sum()),
       "pagerank":{"iterations":pr_iterations,"last_l1_difference":pr_residual,"damping":0.85,"sum":float(rank.sum())},
       "unique_reach_nodes":len(ids),"first_input_id":first,"elapsed_seconds":round(time.monotonic()-start,2),
       "inputs_sha256":{p.name:digest(p) for p in [nodes,edges]}}
    db.close()
    (out/"summary.json").write_text(json.dumps(d,indent=2),encoding="utf-8")
    print(json.dumps(d),flush=True)


def csv_fields(cursor):
    return [col[0] for col in cursor.description]


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("nodes", type=Path);p.add_argument("edges", type=Path)
    p.add_argument("output",type=Path);p.add_argument("--leaders",type=int,default=40)
    a=p.parse_args()
    run(a.nodes,a.edges,a.output,a.leaders)
