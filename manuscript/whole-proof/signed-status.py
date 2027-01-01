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
    "G08": ("conditional","arithmetic-twenty-three.md field-twenty-three.md",
            "Finite normalization and signed strict length. All-prime cost given the quantitative suppliers.",
            "Reconstruct the foundational comparison, local duality and arithmetic estimates upstream."),
    "G14": ("conditional","field-twenty-three.md",
            "One window for plus, minus and two at the rank hypothesis and named arithmetic suppliers.",
            "Derive the rank-three, rank-four, tower, Stickelberger and Lemma K inputs independently."),
    "G31": ("conditional","geometry-twenty-three.md",
            "One column at the retained selection, service, absolute height, rank and frame hypotheses.",
            "Produce those witnesses upstream. Numerical bounds and local minor orders alone are insufficient."),
    "J09": ("conditional","signed-junctions.md",
            "Carry the window from the same row to every character given the named geometry and literature inputs.",
            "Derive the row, automorphy and period inputs and the second half of the endpoint independently."),
    "J12": ("conditional","signed-junctions.md arithmetic-twenty-three.md",
            "Obtain the cutoff before the moving pair and reduce it to the actual host at the stated inputs.",
            "Independently reconstruct the uniform estimates, pair theorem and admitted ranks."),
    "J14": ("conditional","signed-junctions.md field-twenty-three.md",
            "Sum the positive, negative and dyadic terms on one interval including all depths.",
            "Prove all estimates supplying that interval independently."),
    "J16": ("open","signed-junctions.md field-twenty-two.md geometry-twenty-two.md",
            "Common-family selection and arithmetic threshold at the supplied inputs.",
            "Still need the design estimate and its threshold on those rows."),
    "J18": ("open","signed-junctions.md geometry-twenty-two.md",
            "Eligible grid and same-host specialization.",
            "Produce the functional, common grid, integral and quantitative height and covolume witnesses."),
    "J20": ("conditional","signed-junctions.md geometry-twenty-three.md",
            "Through the absolute period and signed slope at the original retained joint witnesses.",
            "Rebuild the quantitative service, absolute signed height and compression inputs.")
}


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    with (HERE/"receipts/address-status.csv").open(newline="") as f:
        data=list(csv.DictReader(f))
    assert len(set(r["id"] for r in data))==len(data)==297
    assert {r["id"] for r in data if r["local"]=="open"}==set(DECISIONS)
    fields=list(data[0])+["consumer_23","notes_23","scope_23","remaining_23"]
    for row in data:
        status,notes,scope,remaining=DECISIONS.get(row["id"],(row["local"],"","",""))
        for name in notes.split():
            assert (HERE/name).is_file()
        row.update(consumer_23=status,notes_23=notes,scope_23=scope,remaining_23=remaining)
    core=[r for r in data if r["population"]=="operation"]
    assert Counter(r["consumer_23"] for r in core)=={"derived":60,"conditional":5}
    assert Counter(r["supplemental_or_provisional"] for r in core)=={"W":34,"C":30,"T":1}
    assert sum(int(r["missing_two_whole"]) for r in core)==54
    assert Counter(r["supplemental_or_provisional"] for r in data if r["population"]=="wider")=={"W":98,"C":99}
    assert len([r for r in data if r["population"]=="junction" and r["local"]=="derived"])==28
    assert Counter(r["consumer_23"] for r in data if r["population"]=="junction")=={
        "derived":28,"conditional":4,"open":2}
    assert {r["id"] for r in data if r["consumer_23"]=="open"}=={"J16","J18"}
    assert Counter(r["local"] for r in core)=={"derived":60,"open":5}
    assert sum(r["junction_uses"]!="0" for r in data if r["population"]=="junction")==2
    with (out/"signed-status.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fields,lineterminator="\n")
        w.writeheader()
        w.writerows(data)
    print(len(data),"identifiers. All earlier columns retained.")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    main(Path(sys.argv[1]))
