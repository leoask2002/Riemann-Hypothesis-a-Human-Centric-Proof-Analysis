"""Replay original graph reachability from the offsets, dest and edge_kind_mask arrays."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[1] / "data"


def closure(roots, count, prerequisites, consumers):
    reached = np.zeros(count, dtype=bool)
    reached[roots] = True
    while True:
        before = np.count_nonzero(reached)
        reached[prerequisites[reached[consumers]]] = True
        if np.count_nonzero(reached) == before:
            return reached


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph_dir", type=Path)
    path = parser.parse_args().graph_dir
    offsets, consumers, kinds = (np.load(path / name, mmap_mode="r") for name in
                                ("offsets.npy", "dest.npy", "edge_kind_mask.npy"))
    report = json.loads((DATA / "graph-summary.json").read_text(encoding="utf-8"))
    n = len(offsets) - 1
    if n != report["release_nodes"] or offsets[-1] != len(consumers) or len(kinds) != len(consumers):
        raise ValueError("Graph dimensions differ from the snapshot")
    roots = [row[0] for row in report["roots"]]
    sources = np.repeat(np.arange(n, dtype=np.int32), np.diff(offsets))
    full = closure(roots, n, sources, consumers)
    keep = np.ones(len(consumers), dtype=bool)
    with (DATA / "example-edges.csv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            a, b = int(row["prerequisite"]), int(row["consumer"])
            start, stop = offsets[a:a+2]
            matches = np.flatnonzero(consumers[start:stop] == b)
            if len(matches) != 1:
                raise ValueError(f"Expected a single projected pair for {a}, {b}")
            keep[start + matches[0]] = False
    body = (kinds & 2) != 0
    actual = {"release_pairs": len(consumers), "union_nodes": int(full.sum()),
              "union_pairs": int(np.count_nonzero(full[consumers])),
              "body_only_reachable": int(closure(roots, n, sources[body], consumers[body]).sum()),
              "after_historical_cut": int(closure(roots, n, sources[keep], consumers[keep]).sum()),
              "cut_pair_count": int(np.count_nonzero(~keep))}
    for key, value in actual.items():
        if value != report[key]:
            raise ValueError(f"{key}: expected {report[key]}, found {value}")
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
