"""Check the pilot's graph edges, routes and release line locators."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "reconstruction-v3"))
from route_audit import PIN, connect, find_paths, incoming, lines

ANCHORS = {
    "A01": 519467,
    "A08": 519470,
    "R01": 773447,
    "B01": 549459,
    "B02": 567850,
    "B03": 971786,
}
EXPORTS = tuple(range(1022210, 1022215))
URL = re.compile(
    r"github\.com/leanprover-community/riemann-hypothesis/blob/"
    r"([^/]+)/src/([^\s)#]+)#L(\d+)(?:-L(\d+))?"
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mask(db, p, c):
    row = db.execute(
        "select kind_mask from edges where prerequisite=? and consumer=?", (p, c)
    ).fetchone()
    return row[0] if row else 0


def replay():
    edges_file = HERE / "pilot-anchors.csv"
    operations_file = HERE / "pilot-operations.csv"
    report = HERE / "pilot-original.md"
    with edges_file.open(encoding="utf-8-sig", newline="") as handle:
        expected = list(csv.DictReader(handle))
    with operations_file.open(encoding="utf-8-sig", newline="") as handle:
        operations = list(csv.DictReader(handle))
    assert {row["id"] for row in operations} == {"B01", "B02", "B03"}
    with connect() as db:
        total = db.execute("select count(*) from nodes").fetchone()[0]
        starts, premises = incoming(db, total)
        negatives = []
        for row in expected:
            p, c, m = map(int, (row["prerequisite"], row["consumer"], row["expected_edge_mask"]))
            assert mask(db, p, c) == m, row
            if m == 0:
                assert not find_paths(c, {p}, starts, premises)[p, c], row
                negatives.append([p, c])
        routes = {}
        for export in EXPORTS:
            paths = find_paths(export, set(ANCHORS.values()), starts, premises)
            for label, anchor in ANCHORS.items():
                path = paths[anchor, export]
                assert path and path[0] == anchor and path[-1] == export
                paths_masks = [mask(db, p, c) for p, c in zip(path, path[1:])]
                assert all(paths_masks)
                routes[f"{label}>{export}"] = {"path": path, "edge_masks": paths_masks}

    locators = {}
    content = report.read_text(encoding="utf-8")
    for pin, file, lo, hi in URL.findall(content):
        assert pin == PIN
        file = unquote(file)
        src = lines(file)
        start, end = int(lo), int(hi or lo)
        assert 1 <= start <= end <= len(src), (file, start, end, len(src))
        locators[f"{file}#L{start}-L{end}"] = {"start": src[start - 1], "end": src[end - 1]}
    return {
        "pin": PIN,
        "node_count": total,
        "marked_direct_pairs": len(expected),
        "checked_absent_paths": negatives,
        "source_locators": locators,
        "all_export_paths": routes,
        "sha256": {file.name: digest(file) for file in (edges_file, operations_file, report)},
    }


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output", type=Path, default=HERE / "pilot-receipt.json")
    args = cli.parse_args()
    receipt = replay()
    args.output.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"Checked {receipt['marked_direct_pairs']} edge records, "
        f"{len(receipt['checked_absent_paths'])} absent directed paths, "
        f"{len(receipt['all_export_paths'])} routes to the five exports, "
        f"and {len(receipt['source_locators'])} pinned source locators."
    )
