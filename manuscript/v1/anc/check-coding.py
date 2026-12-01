"""Pair the two published coding rules by ID and test historical date precision.

Run python anc/check-coding.py from a clean unpacking of the source archive.
The old ledger has 77 rows. Its row-level direct counts refer to two original
candidate labels. The current ledger records whole-operation adjudication.
"""
import calendar
import csv
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
CUTOFF = date(2026, 11, 20)

def date_limits(record):
    """Return the inclusive interval supported by a year, month or full day."""
    parts = [int(piece) for piece in record.split("-")]
    if len(parts) == 1:
        return date(parts[0], 1, 1), date(parts[0], 12, 31)
    if len(parts) == 2:
        year, month = parts
        return date(year, month, 1), date(year, month, calendar.monthrange(year, month)[1])
    if len(parts) == 3:
        precise = date(*parts)
        return precise, precise
    raise ValueError(record)

def date_status(record):
    earliest, latest = date_limits(record)
    if latest < CUTOFF:
        return "before"
    if earliest >= CUTOFF:
        return "at-or-after"
    return "pending"

def load(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def keyed(rows, field):
    indexed = {row[field]: row for row in rows}
    if len(indexed) != len(rows):
        raise ValueError(f"Duplicate {field}")
    return indexed

def main():
    if not __debug__:
        raise RuntimeError("Run this verification with Python assertions enabled.")
    old = keyed(load("earlier-labels.csv"), "record")
    new = keyed(load("operations.csv"), "id")
    exclusions = {"G28", *(f"A{i}" for i in range(22, 27)), *(f"G{i}" for i in range(36, 49))}
    assert set(old) - set(new) == exclusions and set(new) <= set(old)
    assert len(old) == 77 and len(new) == 58
    cells = Counter((old[k]["number_of_qualifying_direct_labels"],
                     new[k]["original_58_whole_use_bin"]) for k in new)
    matrix = [[cells[a, b] for b in ("0", "1", "2+")] for a in ("0", "1", "2")]
    assert matrix == [[6, 3, 5], [4, 11, 6], [0, 0, 23]], matrix
    for label, row in zip(("0", "1", "2"), matrix):
        print("old", label, "vs whole 0 | 1 | 2+ :", *row)
    print("Gains:", *sorted(k for k in new if old[k]["number_of_qualifying_direct_labels"] == "0" and new[k]["original_58_whole_use_bin"] != "0"))
    print("Losses:", *sorted(k for k in new if old[k]["number_of_qualifying_direct_labels"] != "0" and new[k]["original_58_whole_use_bin"] == "0"))
    assert [date_status(x) for x in ("2025","2026","2026-10","2026-11","2026-11-19","2026-11-20","2026-12")] == [
        "before", "pending", "before", "pending", "before", "at-or-after", "at-or-after"]
    evidence = load("historical-evidence.csv")
    assert Counter(date_status(r["date"]) for r in evidence) == {"before":121}
    assert sum(r["date_basis"].startswith("year in frozen bibliography") for r in evidence) == 35
    print("All 121 recorded date intervals strictly precede the cutoff; 35 use a frozen bibliography year.")

if __name__ == "__main__":
    main()
