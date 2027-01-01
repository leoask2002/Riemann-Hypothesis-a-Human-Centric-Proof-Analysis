"""Append the consumer-level decisions without overwriting the historical ledger."""
from collections import Counter
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DECISIONS = {
    "G13": ("conditional", "arithmetic-twenty-two.md trace-twenty-two.md",
            "CountI with the four inputs to LinkedUnlE and the indicated point and level theorems",
            "Prove the marked deformation and lifting inputs upstream. The short proof is restricted to actual points."),
    "G17": ("conditional", "field-twenty-two.md geometry-twenty-two.md",
            "Supply and family selection given VWinAt 401, progression, host and all-row inputs",
            "Derive the progression, moving field, functional and covolume estimates without assuming the suppliers."),
    "G08": ("open", "descent-twenty.md", "Strict signed cohomology",
            "Normalize duality, local lifts and obstruction maps at a common cutoff."),
    "G14": ("open", "descent-twenty.md", "Exterior and dyadic contributions",
            "Control the actual plus, minus and dyadic terms in one window."),
    "G31": ("open", "joint-chain.md geometry-twenty-two.md", "Repeated lifts",
            "Realize the divisibility, height, multiplicity and signed costs together on the changing spaces."),
    "J09": ("open", "arithmetic-twenty-two.md", "Galois row",
            "Pass the signed moving-field estimate through the full endpoint."),
    "J12": ("open", "field-twenty-two.md", "Obstructions",
            "Uniformity for the later prime pair and the full coefficient set."),
    "J14": ("open", "arithmetic-twenty-two.md", "Prime budget",
            "Combine the actual estimates in both complementary cases."),
    "J16": ("open", "field-twenty-two.md geometry-twenty-two.md", "Common host",
            "Prove the two window estimates and thresholds at their own inputs."),
    "J18": ("open", "geometry-twenty-two.md", "Realization",
            "Produce the functional, grid, integral and height witnesses with their estimates."),
    "J20": ("open", "joint-chain.md", "Chain costs",
            "Connect actual arithmetic and geometric estimates at each lift."),
}


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    with (HERE/"receipts/reading-status.csv").open(newline="") as f:
        data=list(csv.DictReader(f))
    assert len(set(r["id"] for r in data))==len(data)==297
    assert {r["id"] for r in data if r["local"]=="open"}==set(DECISIONS)
    fields=list(data[0])+["consumer_22","notes_22","scope_22","remaining_22"]
    for row in data:
        status,notes,scope,remaining=DECISIONS.get(row["id"],(row["local"],"","",""))
        for name in notes.split():
            assert (HERE/name).is_file()
        row.update(consumer_22=status,notes_22=notes,scope_22=scope,remaining_22=remaining)
    core=[r for r in data if r["population"]=="operation"]
    assert Counter(r["consumer_22"] for r in core)=={"derived":60,"conditional":2,"open":3}
    assert Counter(r["supplemental_or_provisional"] for r in core)=={"W":34,"C":30,"T":1}
    assert sum(int(r["missing_two_whole"]) for r in core)==54
    assert Counter(r["supplemental_or_provisional"] for r in data if r["population"]=="wider")=={"W":98,"C":99}
    assert len([r for r in data if r["population"]=="junction" and r["local"]=="derived"])==28
    with (out/"address-status.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fields,lineterminator="\n")
        w.writeheader()
        w.writerows(data)
    print(len(data),"identifiers. All earlier columns retained.")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    main(Path(sys.argv[1]))
