"""Project the public research ledgers onto the reader tables. Use --check to compare."""
import argparse
import csv
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RAW = ROOT / "backwards-audit"


def records(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def table(path, fields, rows, check):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fields, extrasaction="ignore", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    payload = stream.getvalue().encode("utf-8")
    if check:
        if path.read_bytes() != payload:
            raise ValueError(f"Projection differs from {path.name}")
    else:
        path.write_bytes(payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    anchors = {r["id"]: r["source"] for r in records(DATA / "declaration-anchors.csv")}
    operations = records(RAW / "operations.csv")
    evidence = []
    for op in operations:
        for role in ("producer", "consumer"):
            source = op[role]
            op[role + "_source"] = anchors[source] if source.isdecimal() else source
        raw = op["dated_primary_evidence"]
        if raw.startswith("["):
            for entry in json.loads(raw):
                evidence.append(dict(operation=op["id"], locator=entry["name_and_locator"],
                                     url=entry["primary_url"], date=entry["documented_date"],
                                     date_basis=entry["date_basis"], date_evidence_url=entry["date_evidence_url"],
                                     comparison=entry["comparison"]))
        elif raw:
            evidence.append(dict(operation=op["id"], locator=raw, url="", date="",
                                 date_basis="Consult the cited first public versions.", date_evidence_url="",
                                 comparison=op["historical_status"]))
    table(DATA / "operations.csv",
          "id route name historical_status original_58_whole_use_bin reconstruction_status hypothesis_check remaining producer_source consumer_source".split(),
          operations, args.check)
    table(DATA / "historical-evidence.csv",
          "operation locator url date date_basis date_evidence_url comparison".split(), evidence, args.check)
    table(DATA / "junctions.csv",
          "id name status operation_ids_json printed_left_anchor printed_right_anchor producer_consumer_contract first_missing_implication".split(),
          records(RAW / "junctions.csv"), args.check)


if __name__ == "__main__":
    main()
