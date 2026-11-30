"""Join previously source-checked landmarks, preserving declarations outside theorem-only fits."""
import argparse
import csv
from pathlib import Path


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("analysis", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    clustered = read_rows(args.analysis / "clustering/consensus/source-verified-landmarks.csv")
    scores = read_rows(args.analysis / "pillars/pillar_scores.csv")
    anchors = read_rows(args.analysis / "pillars/source_anchors.csv")
    assignments = {row["id"]: row for row in clustered}
    pillars = {row["id"]: row for row in scores}
    assert len(anchors) == len({row["id"] for row in anchors}) == 36
    assert len(assignments) == 34
    columns = ["fit_scope", *clustered[0], "kind", "pillar_reach4"]
    with args.output.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, columns)
        writer.writeheader()
        for a in anchors:
            node = a["id"]
            p = pillars.get(node, {})
            if node in assignments:
                row = dict(assignments[node])
                assert (a["name"], a["file"], a["published_line"]) == (row["name"], row["file"], row["line"])
                row.update(fit_scope="theorem_or_lemma", kind=p.get("kind", "theorem/lemma"))
            else:
                assert p["kind"] == "structure"
                row = dict(fit_scope="outside_theorem_only_fit", id=node, name=a["name"],
                           file=a["file"], line=a["published_line"], kind=p["kind"],
                           five_target_mask=p["target_mask"], release_direct_users=p["direct"],
                           release_heat_x1000=round(float(p["heat"])*1000),
                           release_walks_2=p["w2"], release_walks_3=p["w3"],
                           nearest_headline_distance=p["target_distance"])
            row["pillar_reach4"] = p.get("reach4", "")
            writer.writerow(row)


if __name__ == "__main__":
    main()
