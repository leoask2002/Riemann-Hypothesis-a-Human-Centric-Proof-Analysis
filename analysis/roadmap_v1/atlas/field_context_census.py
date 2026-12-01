"""Join proof-context clusters to directory fields in the five-target theorem union."""
import argparse
import csv
import json
import sqlite3
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import zip_longest
from pathlib import Path


@lru_cache(maxsize=None)
def half_units(field_json):
    fields = json.loads(field_json)
    result = {name: round(2 * fraction) for name, fraction in fields.items()}
    assert sum(result.values()) == 2
    assert all(result[name] == 2 * fraction for name, fraction in fields.items())
    return result


def census(analysis):
    ranks = analysis / "results/rankings.sqlite"
    assignments = analysis / "clustering/consensus/all-assignments.tsv"
    landmarks = analysis / "clustering/consensus/source-verified-landmarks.csv"
    with landmarks.open(encoding="utf-8-sig", newline="") as handle:
        selected = {int(r["id"]) for r in csv.DictReader(handle)}
    groups = defaultdict(Counter)
    counts = Counter()
    sections = Counter()
    witnesses = {}
    projected = cone_size = 0
    with sqlite3.connect(ranks.resolve().as_uri() + "?mode=ro", uri=True) as db:
        rows = db.execute("SELECT id,fields,section,target_mask,name,file,line FROM ranked "
                          "WHERE is_theorem=1 ORDER BY id")
        with assignments.open(encoding="utf-8-sig", newline="") as handle:
            for ranked, cluster in zip_longest(rows, csv.DictReader(handle, delimiter="\t")):
                assert ranked is not None and cluster is not None
                node, field_json, section, mask, name, path, line = ranked
                assert node == int(cluster["node_id"]) and mask == int(cluster["five_target_mask"])
                projected += 1
                if mask == 0:
                    continue
                cone_size += 1
                context = int(cluster["context_cluster"])
                weights = half_units(field_json)
                groups[context].update(weights)
                counts[context] += 1
                sections[section] += 1
                if node in selected:
                    witnesses[node] = {"name": name, "file": path, "line": line,
                                       "context": context, "community": int(cluster["graph_community"]),
                                       "owner": int(cluster["pbs5"]),
                                       "overlap_families": int(cluster["family_count"]),
                                       "field_half_units": weights}
    assert projected == 818755 and cone_size == 648297 and counts[0] == 3792
    assert sum(sections.values()) == sum(counts.values()) == cone_size
    assert all(sum(groups[k].values()) == 2*n for k,n in counts.items())
    with (analysis / "fields_output/field-summary.csv").open(encoding="utf-8-sig") as f:
        check = {row["field"]: round(2 * float(row["node_mass"])) for row in csv.DictReader(f)
                 if row["population"] == "union_theorems"}
    total = sum(groups.values(), Counter())
    assert dict(total) == check
    return {"release": "40e56bab026552e089d7afcfeff08d2defb9c005",
            "scope": "Theorems and lemmas in the full typed dependency union of five targets",
            "release_theorems": projected, "target_union_theorems": cone_size,
            "context_sizes": dict(sorted(counts.items())), "total_field_half_units": dict(total),
            "context_field_half_units": dict(sorted(groups.items())),
            "source_sections": dict(sections.most_common()), "source_landmarks": witnesses}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("analysis", type=Path, help="Existing project analysis directory")
    p.add_argument("output", type=Path, help="Census JSON to write")
    args = p.parse_args()
    args.output.write_text(json.dumps(census(args.analysis), indent=2, ensure_ascii=False),
                           encoding="utf-8")
