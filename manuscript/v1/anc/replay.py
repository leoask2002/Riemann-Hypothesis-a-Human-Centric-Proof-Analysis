"""Replay the manuscript tables from a local checkout of the versioned research artifact.

Usage: python anc/replay.py [PATH_TO_ATLAS]
Optional: --figure PATH.pdf draws the context-cluster figure and requires matplotlib.
The numerical replay requires only the Python standard library.
"""
import argparse
from collections import Counter
import csv
import hashlib
import io
from pathlib import Path
import zipfile


MODELS = ("context_cluster", "ward_cluster", "premises_cluster", "heat_cluster")
EXPECTED_PAIRS = ((36, 7, 13), (27, 16, 13), (30, 8, 18), (38, 5, 13))
EXPECTED_CENSUS = {"2+": (32, 1, 1), "1": (13, 1, 0), "0": (7, 3, 0)}
KIT_SHA256 = "de0916a13f8081ba00154153d5d748a692226b634a401a64e45727b340f1f91e"


def rows(repo, name):
    with (repo / name).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def check(test, message):
    if not test:
        raise ValueError(message)


def census(repo):
    frozen = rows(repo, "reconstruction-v2/rh-methods.csv")
    operations = [r for r in rows(repo, "data/operations.csv") if r["original_58_whole_use_bin"]]
    ids = {r["method_id"] for r in frozen}
    check(len(frozen) == len(ids) == len(operations) == 58, "Expected 58 distinct original operations")
    check(ids == {r["id"] for r in operations}, "Historical and local IDs disagree")
    bins = {r["method_id"]: r["qualifying_uses_bin"] for r in frozen}
    check(all(bins[r["id"]] == r["original_58_whole_use_bin"] for r in operations), "Historical bins disagree")
    counts = Counter((r["original_58_whole_use_bin"], r["reconstruction_status"]) for r in operations)
    print("Historical bin | derived | open | scope")
    for label, expected in EXPECTED_CENSUS.items():
        result = tuple(counts[label, k] for k in ("derived", "open", "scope"))
        print(label, *result, sep=" | ")
        check(result == expected, "Unexpected census result")
    earlier = [r for r in rows(repo, "data/historical-evidence.csv") if r["operation"] in ids]
    check(len(earlier) == 121 and all(r["date"] and r["url"] for r in earlier), "Incomplete frozen evidence")
    check({r["operation"] for r in earlier} == ids, "Missing evidence rows")
    return {(int(r["prerequisite_id"]), int(r["consumer_id"])) for r in frozen}


def pair_counts(repo, frozen_pairs):
    kit_path = repo / "analysis/clustering/cluster-reproduction-kit.zip"
    with kit_path.open("rb") as file:
        digest = hashlib.sha256()
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
    check(digest.hexdigest() == KIT_SHA256, "Unexpected clustering artifact version")
    edges = {(int(r["prerequisite"]), int(r["consumer"])) for r in rows(repo, "data/example-edges.csv")}
    check(len(edges) == 56 and edges == frozen_pairs, "Example edges disagree with historical cards")
    endpoints = {node for edge in edges for node in edge}
    labels = {}
    with zipfile.ZipFile(kit_path) as kit:
        member = "analysis/clustering/statistical/output/statistical-memberships.zip"
        with zipfile.ZipFile(io.BytesIO(kit.read(member))) as nested, nested.open("memberships.tsv") as binary:
            for row in csv.DictReader(io.TextIOWrapper(binary, encoding="utf-8"), delimiter="\t"):
                node = int(row["node_id"])
                if node in endpoints:
                    labels[node] = tuple(int(row[key]) for key in MODELS)
    print("Partition | same | different | unavailable")
    for index, model in enumerate(MODELS):
        counts = Counter()
        for u, v in edges:
            left = labels.get(u, (0,) * len(MODELS))[index]
            right = labels.get(v, (0,) * len(MODELS))[index]
            group = "unavailable" if not left or not right else "same" if left == right else "different"
            counts[group] += 1
        result = tuple(counts[k] for k in ("same", "different", "unavailable"))
        print(model, *result, sep=" | ")
        check(result == EXPECTED_PAIRS[index], "Unexpected example-pair result")


def offline(archive):
    operations = rows(archive, "operations.csv")
    sources = rows(archive, "historical-evidence.csv")
    ids = {row["id"] for row in operations}
    check(len(ids) == len(operations) == 58, "Expected 58 different operations")
    check(len(sources) == 121 and {r["operation"] for r in sources} == ids, "Evidence coverage differs")
    check(all(r["url"] and r["date"] for r in sources), "Missing source link or date")
    # check-coding.py separately tests the historical cutoff at each record's precision.
    print("Historical bin | derived | open | scope")
    for label, expected in EXPECTED_CENSUS.items():
        group = Counter(r["reconstruction_status"] for r in operations if r["original_58_whole_use_bin"] == label)
        result = tuple(group[k] for k in ("derived", "open", "scope"))
        print(label, *result, sep=" | ")
        check(result == expected, "Unexpected historical counts")
    edges = {(int(r["prerequisite_id"]), int(r["consumer_id"])) for r in operations}
    labels = {int(r["node_id"]): r for r in rows(archive, "endpoint-labels.csv")}
    check(len(edges) == 56 and set(labels) == {n for e in edges for n in e}, "Endpoint set differs")
    print("Partition | same | different | unavailable")
    for model, expected in zip(MODELS, EXPECTED_PAIRS):
        result = Counter()
        for u, v in edges:
            left, right = int(labels[u][model] or 0), int(labels[v][model] or 0)
            result["unavailable" if min(left,right) == 0 else "same" if left == right else "different"] += 1
        record = tuple(result[k] for k in ("same", "different", "unavailable"))
        print(model, *record, sep=" | ")
        check(record == expected, "Unexpected endpoint counts")


def draw_figure(repo, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    profile_rows = rows(repo, "analysis/clustering/statistical/output/cluster-profiles.csv") if repo else rows(Path(__file__).resolve().parent, "context-profiles.csv")
    data = [r for r in profile_rows
            if r["method"] == "context"]
    data.sort(key=lambda r: int(r["cluster"]))
    ids = [int(r["cluster"]) for r in data]
    total = [int(r["size"]) for r in data]
    in_cone = [int(r["in_five_cone"]) for r in data]
    check(ids == list(range(1, 17)) and sum(total) == 798081 and sum(in_cone) == 644505,
          "Context cluster sizes disagree with the stated population")
    plt.rcParams.update({"pdf.fonttype": 42, "font.family": "DejaVu Sans", "font.size": 9})
    fig, ax = plt.subplots(figsize=(6.4, 2.55), layout="constrained")
    ax.bar(ids, total, color="#bdcbd3", label="Outside the five-target cone", width=.76)
    ax.bar(ids, in_cone, color="#244b68", label="Inside the five-target cone", width=.76)
    for group, label, x_pos, y_pos in [(4, "A01, G17", 5.05, 138000), (9, "G16", 10.2, 93500)]:
        ax.annotate(label, xy=(group, total[group-1]+2200), xytext=(x_pos, y_pos),
                    arrowprops={"arrowstyle":"-", "color":"#41474a","lw":.8}, fontsize=8)
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles[::-1], labels[::-1], loc="upper right", frameon=False, fontsize=8)
    ax.set(xticks=ids, xlim=(.3,16.7), ylim=(0,235000), yticks=[0,50000,100000,150000,200000],
           xlabel="Context cluster", ylabel="Declarations")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{int(y/1000)}k" if y else "0"))
    ax.grid(axis="y", color="#e1e3e4", lw=.5)
    ax.set_axisbelow(True)
    ax.spines[["right","top"]].set_visible(False)
    fig.savefig(output)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, nargs="?")
    parser.add_argument("--figure", type=Path)
    args = parser.parse_args()
    if args.repo is None:
        offline(Path(__file__).resolve().parent)
    else:
        pair_counts(args.repo, census(args.repo))
    if args.figure:
        draw_figure(args.repo, args.figure)
