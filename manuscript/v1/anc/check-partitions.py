"""Recompute the resolution choices and Rand agreements from the accompanying summaries.

Run python anc/check-partitions.py, or pass a directory containing the three
CSV inputs. The compressed contingency cells are counts from the published full
membership release, excluding an observation only if either chosen label is zero.
"""
import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from math import comb, isclose
from pathlib import Path


def records(directory, name):
    with (directory / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def rand_agreements(directory):
    expected_ari = {("context", "premises"): .770248, ("context", "heat"): .664013,
                    ("context", "ward"): .840914, ("premises", "heat"): .519572,
                    ("premises", "ward"): .786870, ("heat", "ward"): .620813}
    tables = defaultdict(dict)
    for row in records(directory, "partition-contingencies.csv"):
        p = (row["view1"], row["view2"])
        cell = (int(row["label1"]), int(row["label2"]))
        if cell in tables[p] or min(cell) < 1:
            raise ValueError("Invalid assigned-label contingency")
        tables[p][cell] = int(row["count"])
    if set(tables) != set(expected_ari):
        raise ValueError("Expected all six published partition pairs")
    for pair, cells in tables.items():
        row_totals, col_totals = Counter(), Counter()
        for (i, j), count in cells.items():
            row_totals[i] += count
            col_totals[j] += count
        n = sum(cells.values())
        r = sum(comb(v, 2) for v in row_totals.values())
        c = sum(comb(v, 2) for v in col_totals.values())
        t = sum(comb(v, 2) for v in cells.values())
        expected = Fraction(r*c, comb(n, 2))
        ari = (t-expected)/(Fraction(r+c, 2)-expected)
        population = 526219 if "premises" in pair else 798081
        if n != population or abs(float(ari)-expected_ari[pair]) > .0000005:
            raise ValueError(f"Population or rounded agreement disagrees for {pair}")
        print(f"{pair[0]} / {pair[1]}: n={n:,}  ARI={float(ari):.6f}")


def resolutions(directory):
    scans = defaultdict(dict)
    for row in records(directory, "model-selection.csv"):
        scans[row["method"]][int(row["k"])] = row
    selected = {"context": 16, "premises": 12, "heat": 16}
    if scans.keys() != selected.keys():
        raise ValueError("Expected three resolution scans")
    for method, values in scans.items():
        if set(values) != {2, 4, 8, 12, 16, 24, 32, 48}:
            raise ValueError(f"Incomplete scan for {method}")
        lo, hi = min(values), max(values)
        errors = {k: float(row["test_mean_squared_distance"]) for k, row in values.items()}
        gain = {k: (errors[lo]-e)/(errors[lo]-errors[hi])-(k-lo)/(hi-lo) for k, e in errors.items()}
        if any(not isclose(v, float(values[k]["elbow_gain"]), abs_tol=1e-10) for k, v in gain.items()):
            raise ValueError("Chord gains disagree with the published implementation")
        chosen = max((k for k in gain if lo < k < hi), key=gain.get)
        separated = max(values, key=lambda k: float(values[k]["silhouette"]))
        if chosen != selected[method] or separated != 48:
            raise ValueError(f"Unexpected choice for {method}")
        print(f"{method}: elbow k={chosen}, tuning-silhouette k={separated}")
    for row in records(directory, "independent-silhouette.csv"):
        print(f"{row['method']}: final-fit silhouette on {row['sample']} rows = {float(row['silhouette']):.3f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    resolutions(args.directory)
    rand_agreements(args.directory)
