"""Audit the full structural scope or follow any one result to a public target.

Requires the original project rankings.sqlite (linked in the accompanying guide).
Uses Python 3 and its standard library. Opens the database read-only.
"""
import argparse
import json
from pathlib import Path
import sqlite3

BASE = "https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/"


def scope(db):
    targets = {row[0] for row in db.execute("SELECT name FROM target_key")}
    starts = {row[0] for row in db.execute(
        "SELECT n.name FROM scores s JOIN nodes n USING(id) "
        "WHERE s.target_mask <> 0 AND s.target_distance = 0")}
    if starts != targets or len(starts) != 5:
        raise ValueError("The distance-zero roots do not equal the five target names")
    census = dict(db.execute(
        "SELECT n.kind, COUNT(*) FROM nodes n JOIN scores s USING(id) "
        "WHERE s.target_mask <> 0 GROUP BY n.kind"))
    by_distance = dict(db.execute(
        "SELECT target_distance, COUNT(*) FROM scores WHERE target_mask <> 0 "
        "GROUP BY target_distance ORDER BY target_distance"))
    # Every member of the marked set must have a path to a root, or be a root.
    isolated = db.execute(
        "SELECT COUNT(*) FROM scores p WHERE p.target_mask <> 0 AND "
        "(p.target_distance < 0 OR (p.target_distance > 0 AND NOT EXISTS ("
        "SELECT 1 FROM edges e JOIN scores c ON c.id=e.consumer "
        "WHERE e.prerequisite=p.id AND c.target_mask <> 0 "
        "AND c.target_distance=p.target_distance-1)))").fetchone()[0]
    # Every internal prerequisite of every marked consumer must also belong.
    leaks = db.execute(
        "SELECT COUNT(*) FROM edges e JOIN scores c ON c.id=e.consumer "
        "JOIN scores p ON p.id=e.prerequisite "
        "WHERE c.target_mask<>0 AND p.target_mask=0").fetchone()[0]
    if isolated or leaks:
        raise ValueError("The structural coverage checks failed")
    report = {"typed_union": sum(census.values()), "by_kind": census,
              "by_min_distance": by_distance, "public_targets": sorted(targets),
              "missing_descent_witnesses": isolated, "missing_internal_prerequisites": leaks}
    return report


def walk(db, node):
    info = db.execute(
        "SELECT n.name,n.file,n.line,n.kind,s.target_mask,s.target_distance "
        "FROM nodes n JOIN scores s USING(id) WHERE id=?", (node,)).fetchone()
    if info is None:
        raise ValueError(f"Unknown release ID {node}")
    if not info[4]:
        raise ValueError(f"{node} is outside the five-target union")
    steps = []
    while True:
        name, path, line, kind, mask, distance = info
        step = {"id": node, "name": name, "kind": kind, "targets_mask": mask,
                "distance_remaining": distance, "source": f"{BASE}{path}#L{line}"}
        steps.append(step)
        if distance == 0:
            return steps
        nxt = db.execute(
            "SELECT e.consumer,e.kind_mask FROM edges e JOIN scores c ON c.id=e.consumer "
            "WHERE e.prerequisite=? AND c.target_mask<>0 AND c.target_distance=? "
            "ORDER BY CASE WHEN (e.kind_mask & 2) <> 0 THEN 0 ELSE 1 END,e.consumer LIMIT 1",
            (node, distance-1)).fetchone()
        if nxt is None:
            raise ValueError(f"Missing witness from {node}")
        node, mask = nxt
        step["next_usage"] = {1:"type", 2:"body", 3:"both"}[mask]
        info = db.execute(
            "SELECT n.name,n.file,n.line,n.kind,s.target_mask,s.target_distance "
            "FROM nodes n JOIN scores s USING(id) WHERE id=?", (node,)).fetchone()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--id", type=int, help="Show a shortest witnessed route to a public target")
    args = parser.parse_args()
    with sqlite3.connect(args.database.resolve().as_uri()+"?mode=ro", uri=True) as db:
        result = scope(db) if args.id is None else walk(db, args.id)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
