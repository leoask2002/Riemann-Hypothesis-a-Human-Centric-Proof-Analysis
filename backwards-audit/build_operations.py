"""Produce the operation table without changing the frozen 58-card inventory."""
from collections import Counter, defaultdict
import csv
import json
import re

from audit_graph import CARDS, HERE, LEDGER, ROOT, read_rows


def compact(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def frozen_evidence(item, dates):
    evidence = []
    for i in range(1, 5):
        name, url, match = [item.get(f"source_{i}_{suffix}", "") for suffix in ("name", "url", "match")]
        if not url:
            continue
        years = re.findall(r"\b(?:1[5-9]\d{2}|20[0-2]\d)\b", name)
        dated = re.search(r"arxiv\.org/(?:abs|pdf)/(\d\d)(0[1-9]|1[0-2])\.", url)
        date_url = url
        if url in dates:
            date, date_basis, date_url = (dates[url][k] for k in ("date", "kind", "evidence_url"))
        elif years:
            date, date_basis = years[0], "year in frozen bibliography; consult primary locator"
        elif dated:
            date = f"20{dated[1]}-{dated[2]}"
            date_basis = "month encoded in arXiv identifier; initial upload month"
        else:
            date, date_basis = "", "date has not been transcribed in this export"
        evidence.append({"name_and_locator": name, "primary_url": url, "documented_date": date,
                         "date_basis": date_basis, "date_evidence_url": date_url, "comparison": match})
    return evidence


def main():
    historical_rows = read_rows(ROOT / "cross-study-audit/update/historical-use-and-attribution.csv")
    historical = defaultdict(list)
    for row in historical_rows:
        if row["inventory"].startswith("RH"):
            historical[row["id"]].append(row)
    cards = {r["method_id"]: r for r in read_rows(CARDS)}
    baseline = [r for r in read_rows(LEDGER) if r["kind"] == "operation"]
    assert len(cards) == 58 and len(baseline) == 66
    bins = Counter(r["qualifying_uses_bin"] for r in cards.values())
    assert bins == {"2+": 34, "1": 14, "0": 10}
    dates = {r["primary_url"]: r for f in sorted(HERE.glob("historical-dates-*.csv"))
             for r in read_rows(f) if r["date"]}
    header = ["id", "route", "name", "producer", "consumer", "historical_status",
              "original_58_whole_use_bin", "reconstruction_status", "dated_primary_evidence",
              "hypothesis_check", "remaining", "report", "author_attribution", "documented_influence",
              "frozen_anchor_locations"]
    out = []
    missing_dates = records = 0
    for row in baseline:
        i = row["id"]
        card = cards.get(i, {})
        old = historical[i]
        ref = next((r for r in old if r["idea"] == card.get("operation")), old[0] if old else {})
        evidence = frozen_evidence(ref, dates)
        missing_dates += sum(not e["documented_date"] for e in evidence)
        records += len(evidence)
        status = row["v34a"]
        out.append({
            "id": i, "route": "original", "name": row["name"], "producer": row["producer"],
            "consumer": row["consumer"], "historical_status": (
                "whole-operation use in frozen map" if card and card["qualifying_uses_bin"] != "0" else
                "constituent precedent in frozen map" if card else "subsequent reconstruction outside frozen map"),
            "original_58_whole_use_bin": card.get("qualifying_uses_bin", ""),
            "reconstruction_status": status, "dated_primary_evidence": compact(evidence),
            "hypothesis_check": " ".join(x for x in (row["historical_scope"], row["v34_scope"], row["v34a_scope"]) if x),
            "remaining": row["v34_scope"] if status == "open" else "",
            "report": "|".join(x for x in (row["prior_report"], row["v34_evidence"], row["v34a_evidence"]) if x),
            "author_attribution": ref.get("attribution_detail", row["author_credit"]),
            "documented_influence": row["documented_influence"],
            "frozen_anchor_locations": card.get("source_lines_json", "[]"),
        })
    for route, file in (("original pilot", "pilot-operations.csv"), ("Sernau comparison", "compact-operations.csv")):
        for r in read_rows(HERE / file):
            checked = r["historical_status"].replace("_", " ").startswith("checked composition")
            out.append({**r, "route": route,
                        "reconstruction_status": "locally checked at stated inputs" if checked else "open at stated scope"})
    assert len(out) == len({r["id"] for r in out})
    with (HERE / "operations.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
        writer.writeheader()
        writer.writerows(out)
    stats = dict(total_rows=len(out), original_edition_34a_rows=len(baseline), original_58_bins=dict(bins),
                 imported_historical_citation_entries=records, imported_without_transcribed_date=missing_dates,
                 by_route=dict(Counter(r["route"] for r in out)),
                 by_resolution=dict(Counter(r["reconstruction_status"] for r in out)))
    (HERE / "operations-receipt.json").write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
