"""Compare graph-based attention rules. Run from the extracted project, using Python, pandas and NumPy."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd


def digest(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def consumer_scores(src, dst, labels, n):
    # Every surviving consumer has a positive, 1-based label.
    k = int(labels.max())
    assert np.all(labels[dst] > 0)
    occupied, count = np.unique(src.astype(np.int64) * k + (labels[dst] - 1), return_counts=True)
    owners = occupied // k
    square_sum = np.zeros(n, np.int64)
    np.add.at(square_sum, owners, count * count)
    degree = np.bincount(src, minlength=n)
    dispersion = np.zeros(n, np.float64)
    nonempty = degree > 0
    denom = degree[nonempty] ** 2
    dispersion[nonempty] = (denom - square_sum[nonempty]) / denom
    balanced_degree = np.zeros(n, np.float64)
    balanced_degree[nonempty] = (denom - square_sum[nonempty]) / degree[nonempty]
    return degree, dispersion, balanced_degree


def order(ids, scores):
    return ids[np.lexsort((ids, -scores[ids]))]


def overlap(left, right):
    intersection = len(set(left.tolist()) & set(right.tolist()))
    return {"shared": intersection, "jaccard": intersection / (len(left) + len(right) - intersection)}


def pareto_front(ids, degree, dispersion):
    # At a given degree level, only its highest dispersion can be nondominated.
    sorted_ids = ids[np.lexsort((ids, -dispersion[ids], -degree[ids]))]
    best_above = -1.0
    frontier = []
    for _, group in itertools.groupby(sorted_ids, key=degree.__getitem__):
        group = list(group)
        high = dispersion[group[0]]
        if high > best_above:
            frontier.extend(i for i in group if dispersion[i] == high)
            best_above = high
    return np.array(frontier, dtype=np.int64)


def summarize(ids, degree, values, ctx, target_mask):
    ranked = {name: order(ids, scores) for name, scores in values.items()}
    result = {"eligible": len(ids), "overlaps": {}, "top100": {}}
    for cut in (25, 100, 500):
        result["overlaps"][cut] = {
            a + "_" + b: overlap(ranked[a][:cut], ranked[b][:cut])
            for a, b in itertools.combinations(values, 2)
        }
    for name, rank in ranked.items():
        top = rank[:100]
        cutoff = values[name][top[-1]]
        tied = ids[values[name][ids] == cutoff]
        result["top100"][name] = {
            "cutoff": float(cutoff),
            "number_at_cutoff": len(tied),
            "top100_at_cutoff": int(np.sum(values[name][top] == cutoff)),
            "median_users": float(np.median(degree[top])),
            "median_context_dispersion": float(np.median(values["disp_context"][top])),
            "source_contexts": int(len(set(ctx[top].tolist()))),
            "target_union": int(np.sum(target_mask[top] > 0)),
        }
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("analysis", type=Path, help="Folder containing results/ and clustering/consensus/.")
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    assignments = args.analysis / "clustering/consensus/all-assignments.tsv"
    paths = [args.analysis / "results" / name for name in ("offsets.npy", "dest.npy", "edge_kind_mask.npy")]
    offsets, dst, flags = (np.load(p, mmap_mode="r") for p in paths)
    n = len(offsets) - 1
    assert n == 1_063_440 and len(dst) == len(flags) == 10_944_946
    columns = ["node_id", "proof_users", "proof_prerequisites", "context_cluster", "ward_cluster",
               "release_heat_x1000", "five_target_mask"]
    assignment = pd.read_csv(assignments, sep="\t", usecols=columns, dtype=np.int32)
    ids = assignment.node_id.to_numpy()
    assert len(ids) == 818_755 and np.all(np.diff(ids) > 0)
    is_theorem = np.zeros(n, dtype=bool)
    is_theorem[ids] = True
    src = np.repeat(np.arange(n, dtype=np.int32), np.diff(offsets))
    keep = ((flags & 2) != 0) & is_theorem[src] & is_theorem[dst]
    src, dst = src[keep], dst[keep]
    assert len(src) == 1_699_281

    def column(name):
        result = np.zeros(n, dtype=np.int64)
        result[ids] = assignment[name].to_numpy()
        return result

    ctx, ward, target = (column(c) for c in ("context_cluster", "ward_cluster", "five_target_mask"))
    degree, dispersion, balanced = consumer_scores(src, dst, ctx, n)
    _, ward_dispersion, ward_balanced = consumer_scores(src, dst, ward, n)
    assert np.array_equal(degree, column("proof_users"))
    assert np.array_equal(np.bincount(dst, minlength=n), column("proof_prerequisites"))
    assert np.all((ctx > 0) == (ward > 0))
    assert np.array_equal(ctx > 0, (degree + column("proof_prerequisites")) > 0)
    release_heat = column("release_heat_x1000")
    values = {"degree": degree, "heat": release_heat, "disp_context": dispersion,
              "breadth_context": balanced, "disp_ward": ward_dispersion, "breadth_ward": ward_balanced}
    eligible = ids[degree[ids] >= 4]
    main_run = summarize(eligible, degree, values, ctx, target)
    floor_sensitivity = {}
    for floor in (8, 16):
        cohort = ids[degree[ids] >= floor]
        floor_sensitivity[floor] = {
            "eligible": len(cohort),
            "top100_vs_floor4": {name: overlap(order(cohort, score)[:100], order(eligible, score)[:100])
                                 for name, score in values.items()},
        }
    frontier = pareto_front(eligible, degree, dispersion)
    assert len(frontier) > 0
    assert all(not np.any((degree[eligible] >= degree[i]) & (dispersion[eligible] >= dispersion[i])
                          & ((degree[eligible] > degree[i]) | (dispersion[eligible] > dispersion[i])))
               for i in frontier)
    output = {"commit": "40e56bab026552e089d7afcfeff08d2defb9c005",
              "sha256": {p.name: digest(p) for p in (assignments, *paths)},
              "ownership": n, "theorems": len(ids), "classified": int(np.sum(ctx > 0)),
              "zero_incidence": int(np.sum(ctx[ids] == 0)),
              "no_users": int(np.sum(degree[ids] == 0)), "edges": len(src),
              "floor4": main_run, "degree_floor_sensitivity": floor_sensitivity,
              "pareto": {"count": len(frontier), "pairs": sorted(set((int(degree[i]), float(dispersion[i])) for i in frontier), reverse=True),
                         "in_top100_by_rule": {name: overlap(frontier, order(eligible, score)[:100])["shared"]
                                               for name, score in values.items()}}}
    args.output.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
