"""Carry the frozen 100-row register into edition 3.4."""
from collections import Counter
import csv
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/"reconstruction-v3-3"/"ledger.csv"
AR=("integral-transfer.md","noncritical-fitting.md","core-descent.md","fixed-tower.md")
TRACE=("all-marks.md","congruence-ideal.md")
AFTER_AR="../reconstruction-v3-4-companion/exceptional.md"
AFTER_GEO="../reconstruction-v3-4-companion/absolute-height.md"
TRACE=TRACE+(AFTER_AR,)
GEO=("slice-height.md","geometry-cut.md","mean-height.md","theta-frame.md","theta-test.md",
     "bergman.md","chart-local.md","definite-mass.md","mass-transfer.md","bergman-assembly.md")
GEO=GEO+(AFTER_GEO,)
WINDOW=("boundary-windows.md","contact.md")
UPDATES={
    "G08":(AR,"All primes and depths of inherited CM classes now fit for d h² ≤ x^(a ε), a < 4/5. On every top dyadic core, the strict 2-primary group vanishes at every weight. The components on the full host not obtained from these descents remain open."),
    "G13":(TRACE,"At the positive 602/19 datum every weight e≡6 (mod 18) has infinitely many separating marks where all type-II candidates give valuation zero. Only type-I systems with solvable residual image over K and identity residual Frobenius can contribute there. Their existence and combined depth remain open."),
    "G14":(AR+TRACE,"The finite-index transfer keeps deep small-prime torsion. At p−1 dividing h the full strict core descends to an explicit layer. The complementary host representations and the full set of weights and primes still require a common budget."),
    "G17":(WINDOW+AR+GEO,"The earlier exact algebraic contact gives the weighted mesh for all fixed levels at that exponent and the unit bound strictly above it. Producing both family estimates at the same chosen field for all exponents above one half remains open."),
    "G31":(GEO,"The relative determinant, harmonic frame, finite theta tests and normalized Bergman bound on an admitted principal-level cover are derived. The model-specific signed mean, fixed-test global theta identity and integral jet divisibility, and flat-shift comparison are still required on the same admissible chain."),
    "J09":(AR+TRACE,"At the positive datum a common separating Frobenius class rules out reducible, dihedral and nonsolvable type-II residual packets together. The remaining alternatives and the universal trace budget still require witnesses."),
    "J12":(AR,"The degree-weight subrange and full-depth core statements have thresholds uniform in the auxiliary pair. The universal cohomology inequality across the remaining field components is open."),
    "J14":(AR+TRACE,"Restriction/transfer controls the specified whole invariant contributions. A bound summing the unrestricted normalized orbit lengths on every allowed host remains necessary."),
    "J16":(WINDOW+AR+GEO,"The selected host must satisfy both complete geometric and integral arithmetic premises on every required window. The earlier all-height result has a strictly larger limiting exponent than one half."),
    "J18":(GEO,"The aggregate determinant on an admitted component, the harmonic frame and a finite height-error allowance are explicit. Absolute signed height and simultaneous short cusp sections are still needed on the arithmetic grid."),
    "J20":(GEO,"The relative determinant and component Petersson steps are derived at the required constants. The global signed mean, fixed-test theta spanning, integral jet valuations and flat determinant calibration at the moving cover require independent estimates."),
}


def build():
    with OLD.open(encoding="utf-8-sig",newline="") as f:
        base=list(csv.DictReader(f))
    assert len(base)==len({row["id"] for row in base})==100
    assert {row["id"] for row in base if row["v33"]=="open"}==set(UPDATES)
    rows=[]
    for row in base:
        refs,scope=UPDATES.get(row["id"],((),"Earlier scope and decision retained."))
        rows.append(row|{"v34":row["v33"],"v34_scope":scope,"v34_evidence":"|".join(refs)})
    with (HERE/"ledger.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    score={k:dict(Counter(r["v34"] for r in rows if r["kind"]==k)) for k in ("operation","junction")}
    score.update(conditional_exports=5,independently_reconstructed_end_to_end=0,
                 new_inventory_ids=0,pending_individual_dispositions=0)
    (HERE/"scoreboard.json").write_text(json.dumps(score,indent=2)+"\n",encoding="utf-8")
    lines=["# Historical reconstruction v3.4 · complete register","",
           "All 66 operations and 34 junctions retain their original identifiers. The CSV includes the earlier historical matches, author credit, dependency anchors and prior judgments. Eleven rows remain open. Their current proof obligations follow.",""]
    for r in rows:
        if r["id"] in UPDATES:
            links=" · ".join(f"[{Path(f).stem.replace('-',' ')}]({f})" for f in UPDATES[r["id"]][0])
            lines += [f"**{r['id']} · {r['name']}.** {r['v34_scope']} {links}",""]
    lines+=["## Complete inventory","","| ID | Method or junction | Edition 3.3 | Edition 3.4 |","| --- | --- | --- | --- |"]
    for r in rows:
        n=r["name"].replace("|",r"\|")
        lines.append(f"| {r['id']} | {n} | {r['v33']} | {r['v34']} |")
    lines+="","[Frozen edition 3.3 register (workspace edition)",""]
    (HERE/"ledger.md").write_text("\n".join(lines),encoding="utf-8")
    return score


if __name__=="__main__":
    print(json.dumps(build()))
