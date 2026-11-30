"""Regenerate the full comparison table from the frozen edition 3.1 tables."""
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "reconstruction-v3-1"
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"

REPORTS = {
    "arithmetic": "one-char.md",
    "grid": "grid-level-check.md|core-pair.md|grid-assembly.md|grid-assembly-check.md",
    "chain": "actual-valuation.md|flag-frames.md|flag-frame-review.md|weyl-endpoint.md",
    "period": "period-field.md",
}
CASES = {
    "G08": ("arithmetic", "For the surviving sign, bound the length uniformly after the dyadic field pair varies and before the coefficient primes are specified."),
    "G13": ("arithmetic", "For one marked element obtain finite weight-zero algebra, automorphy of the required characteristic-zero points and a sufficient sum of valuations at the same separating element. The positive GD progression rules out empty witnesses."),
    "G14": ("arithmetic", "Control the complementary dyadic characters and the full range of weights, for all coefficient primes on the same growing pages. Computing an individual Selmer length can terminate with no suitable uniform rate."),
    "G17": ("arithmetic chain period", "Give the simultaneous arithmetic inequality and design closure on the chosen family, or bound its fixed-character sampled sum on arbitrarily late full windows. A finite window or GRH-conditional estimate is insufficient."),
    "G25": ("grid", ""),
    "G31": ("chain period", "Place the actual integral period, its derivative and signed global heights in a single moving chain and prove the uniform slope comparison on that same realization."),
    "G49": ("period chain", "At 361117 identify the adelic oscillator phase and determinant character with the normalized finite lattice intertwiner on every moved vacuum. Use the same row and column identifications for the period contraction and quantitative inverse comparison. One coefficient field per fixed host now suffices for the selected jets."),
    "J09": ("arithmetic", "Carry the signed moving-field obstruction bound through the every-character endpoint."),
    "J12": ("arithmetic", "Obtain thresholds uniform in the subsequently chosen pair and the full coefficient-prime set."),
    "J14": ("arithmetic", "Sum the complementary obstruction over all primes and weights on the same late pages."),
    "J16": ("arithmetic chain period", "Derive the same-index design and arithmetic window estimates, including the two thresholds. The selection logic itself closes."),
    "J18": ("grid chain period", "Identify the grid used by the arithmetic and period constructions and establish the quantitative comparison and covolume there. Weak separation is now available on each eligible grid."),
    "J20": ("chain period", "Pass from all-frame local integral tests to the signed global height and slope estimate with the same period and word-dependent normalizations."),
}


def read(name):
    with (OLD / (name + ".csv")).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def ledger():
    result = []
    for filename, kind, status in (
        ("operations-v31", "operation", "v31_decision"),
        ("additional-operations-v31", "operation", "status"),
        ("junctions-v31", "junction", "v31_decision"),
    ):
        for old in read(filename):
            label = old["id"]
            topics, remaining = CASES.get(label, ("", ""))
            evidence = "|".join(REPORTS[group] for group in topics.split())
            result.append(dict(
                id=label, kind=kind, name=old["name"], v31=old[status],
                v32="derived" if label == "G25" else old[status],
                evidence=evidence, remaining=remaining,
                register=filename + ".csv",
                prior_report=old.get("v31_reports") or old.get("report") or "",
                producer=old.get("producer_id") or old.get("producer_ids") or old.get("left_anchor"),
                consumer=old.get("consumer_id") or old.get("consumer_ids") or old.get("right_anchor"),
                historical_uses=old.get("original_58_qualifying_uses", ""),
                historical_scope=old.get("original_58_scope_of_match") or old.get("whole_operation_precedent", ""),
                author_credit=old.get("v3_author_credit") or old.get("author_credit", ""),
                documented_influence=old.get("v3_documented_influence", ""),
            ))
    return result


def main():
    rows = ledger()
    assert len(rows) == len({r["id"] for r in rows}) == 100
    assert {r["id"] for r in rows if r["v31"] == "open"} == set(CASES)
    with (HERE / "ledger.csv").open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    score = {"release": PIN, "edition": "3.2"}
    for kind in ("operation", "junction"):
        score[kind] = {key: dict(Counter(r[key] for r in rows if r["kind"] == kind))
                       for key in ("v31", "v32")}
    assert score["operation"]["v32"] == {"derived": 59, "open": 6, "scope": 1}
    assert score["junction"]["v32"] == {"derived": 28, "open": 6}
    score.update(conditional_exports=5, end_to_end_historical_exports=0,
                 untested_inventory_junctions=0, additional_inventory_candidates=0,
                 historical_58={"two_or_more": 34, "one": 14, "components": 10})
    (HERE / "scoreboard.json").write_text(json.dumps(score, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
