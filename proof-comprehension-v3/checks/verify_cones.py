"""Rebuild all five project dependency cones directly from the SQLite edge relation.

python verify_cones.py path/to/rankings.sqlite [--out path/to/output]
The source database is opened read-only. Python 3.9+ standard library.
"""
import argparse
from array import array
from collections import Counter, deque
from contextlib import closing
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

RELEASE = "40e56bab026552e089d7afcfeff08d2defb9c005"
PUBLIC = {
    1: "riemannHypothesis",
    2: "riemannZeta_eq_zero_re",
    4: "LFunction_ne_zero_of_half_lt_re",
    8: "LFunction_eq_zero_re",
    16: "LFunction_eq_zero_re_of_isPrimitive",
}


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def root_ids(db):
    if dict(db.execute("SELECT bit, name FROM target_key")) != PUBLIC:
        raise ValueError("Target names or bit codes differ from the five public exports")
    result = []
    for bit, name in PUBLIC.items():
        rows = db.execute(
            "SELECT id, file, line, kind FROM nodes WHERE name=?", (name,)).fetchall()
        if len(rows) != 1 or rows[0][1] != "Main.lean" or rows[0][3] != "theorem":
            raise ValueError(f"Unresolved public export: {name}")
        result.append((bit, name, rows[0][0], rows[0][2]))
    return result


def incoming(db, size):
    starts = array("I", [0])
    premises = array("I")
    for consumer, prerequisite in db.execute(
            "SELECT consumer, prerequisite FROM edges ORDER BY consumer, prerequisite"):
        if not 0 <= prerequisite < size or not 0 <= consumer < size:
            raise ValueError("An edge refers to an ID outside the catalogue")
        while len(starts) <= consumer:
            starts.append(len(premises))
        premises.append(prerequisite)
    while len(starts) <= size:
        starts.append(len(premises))
    return starts, premises


def explore(root, starts, premises):
    distance = array("i", [-1]) * (len(starts) - 1)
    distance[root] = 0
    pending = deque([root])
    visited_edges = 0
    while pending:
        consumer = pending.popleft()
        begin, end = starts[consumer], starts[consumer + 1]
        visited_edges += end - begin
        next_depth = distance[consumer] + 1
        for i in range(begin, end):
            supplier = premises[i]
            if distance[supplier] == -1:
                distance[supplier] = next_depth
                pending.append(supplier)
    histogram = Counter(distance)
    histogram.pop(-1, None)
    return distance, visited_edges, dict(sorted(histogram.items()))


def write_catalog(db, destination, size, starts, roots, distances):
    masks = Counter()
    kinds = Counter()
    discrepancies = Counter()
    evidence = []
    all_bits = sum(bit for bit, *_ in roots)
    inclusive_edges = 0
    intersection_edges = 0
    seen_rows = 0
    fields = ["id", "name", "kind", "file", "line", "target_mask", "min_distance"]
    fields += [f"distance_bit_{bit}" for bit, *_ in roots]
    query = ("SELECT n.id,n.name,n.kind,n.file,n.line,s.target_mask,s.target_distance "
             "FROM nodes n LEFT JOIN scores s ON n.id=s.id ORDER BY n.id")
    with destination.open("wb") as raw, gzip.GzipFile(
            filename="", fileobj=raw, mode="wb", compresslevel=6, mtime=0) as packed, \
            io.TextIOWrapper(packed, encoding="utf-8", newline="") as out:
        tsv = csv.writer(out, delimiter="\t", lineterminator="\n")
        tsv.writerow(fields)
        for node, name, kind, file, line, old_mask, old_dist in db.execute(query):
            if node != seen_rows:
                raise ValueError("Missing or repeated release ID during comparison")
            seen_rows += 1
            depths = [data[node] for data in distances]
            mask = sum(bit for (bit, *_), depth in zip(roots, depths) if depth >= 0)
            minimum = min((depth for depth in depths if depth >= 0), default=-1)
            if mask != old_mask or minimum != old_dist:
                discrepancies["mask"] += int(mask != old_mask)
                discrepancies["min_distance"] += int(minimum != old_dist)
                if len(evidence) < 20:
                    evidence.append([node, mask, old_mask, minimum, old_dist])
            masks[mask] += 1
            if mask:
                tsv.writerow([node, name, kind, file, line, mask, minimum, *depths])
                kinds[kind] += 1
                inclusive_edges += starts[node + 1] - starts[node]
            if mask == all_bits:
                intersection_edges += starts[node + 1] - starts[node]
    if seen_rows != size:
        raise ValueError("Incomplete comparison with release node table")
    return {"node_masks_compared": seen_rows, "mask_discrepancies": discrepancies["mask"],
            "nearest_distance_discrepancies": discrepancies["min_distance"],
            "first_discrepancies": evidence, "by_exact_target_mask": dict(sorted(masks.items())),
            "inclusive_union_nodes": size-masks[0], "all_five_intersection_nodes": masks[all_bits],
            "union_internal_edges": inclusive_edges, "intersection_internal_edges": intersection_edges,
            "outside_these_five": masks[0], "union_by_kind": dict(sorted(kinds.items())),
            "catalog_fields": fields}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    uri = args.database.resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as db, TemporaryDirectory(dir=args.out) as tmp:
        scratch = Path(tmp)
        db.execute("BEGIN")
        size, first, last = db.execute("SELECT count(*),min(id),max(id) FROM nodes").fetchone()
        if first != 0 or last != size-1:
            raise ValueError("Expected contiguous nonnegative release IDs")
        if db.execute("SELECT COUNT(*) FROM scores").fetchone()[0] != size:
            raise ValueError("Unexpected number of pre-existing score rows")
        roots = root_ids(db)
        starts, premises = incoming(db, size)
        edge_kinds = dict(db.execute("SELECT kind_mask, COUNT(*) FROM edges GROUP BY kind_mask"))
        if set(edge_kinds) != {1, 2, 3} or sum(edge_kinds.values()) != len(premises):
            raise ValueError("Unexpected typed-edge relation")
        distances = []
        public = []
        for bit, name, root, line in roots:
            depths, edges, histogram = explore(root, starts, premises)
            distances.append(depths)
            public.append({"name": name, "bit": bit, "release_id": root,
                           "source_file": "Main.lean", "line": line,
                           "inclusive_nodes": sum(histogram.values()), "internal_edges": edges,
                           "max_shortest_distance": max(histogram), "by_distance": histogram})
        catalog = scratch / "scoped-declarations.tsv.gz"
        comparison = write_catalog(db, catalog, size, starts, roots, distances)
        if comparison["mask_discrepancies"] or comparison["nearest_distance_discrepancies"]:
            raise ValueError(f"Previous graph labels disagree: {comparison['first_discrepancies']}")
        db.rollback()
        report = {"release": RELEASE, "database_sha256": sha256(args.database),
                  "edge_relation": "One directed project prerequisite-to-consumer pair, "
                                   "present in type, body, or both; public roots are included.",
                  "method": "Read consumer/prerequisite edge pairs and construct incoming adjacency. "
                            "Run a separate unweighted breadth-first traversal from each public export. "
                            "Compare all resulting five-bit masks and nearest distances with scores only afterwards.",
                  "scope_limit": "Project declarations in this graph only. Imported library constants, "
                                 "source-level subterms, mathematical meaning and reader mastery are outside this count.",
                  "release_nodes": size, "release_unique_edges": len(premises),
                  "edge_kind_counts": {"type_only": edge_kinds[1], "body_only": edge_kinds[2],
                                       "type_and_body": edge_kinds[3]},
                  "per_target": public, **comparison, "catalog": catalog.name,
                  "catalog_bytes": catalog.stat().st_size, "catalog_sha256": sha256(catalog),
                  "source_base": f"https://github.com/leanprover-community/riemann-hypothesis/blob/{RELEASE}/src/"}
        receipt = scratch / "cone-receipt.json"
        receipt.write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
        catalog.replace(args.out / catalog.name)
        receipt.replace(args.out / receipt.name)
        print(json.dumps({k: report[k] for k in ["node_masks_compared","inclusive_union_nodes",
                         "all_five_intersection_nodes","union_internal_edges","release_unique_edges",
                         "mask_discrepancies","nearest_distance_discrepancies","catalog_bytes","catalog_sha256"]}))


if __name__ == "__main__":
    main()
