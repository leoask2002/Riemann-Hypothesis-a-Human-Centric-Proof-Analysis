"""Carry every earlier decision forward and append the edition 3.3 judgments."""
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "reconstruction-v3-2"
ARITHMETIC = "moving-classes.md|all-prime-depth.md|detecting-primes.md|positive-depth.md|depth-review.md"
TRACE = "positive-trace.md|trace-review.md|second-packet.md|two-mark-budget.md|orbit-coverage.md|composite-packet.md"
PERIOD = "period-verdict.md|model-inputs.md|split-character.md|inert-vacuum.md|maslov.md|inverse-period.md|actual-jet.md"
SLOPE = "actual-jet.md|inverse-period.md|cusp-determinant.md|integral-slice.md"
updates = {
    "G08": (ARITHMETIC, "Bound the remaining integral depths and primes of the surviving sign uniformly on the varying dyadic fields. The bound on the first R layers holds on the moving field itself."),
    "G13": (ARITHMETIC+"|"+TRACE, "Obtain enough integral trace valuation at every separating element and every GD tuple. Actual type-II packets now pay the positive length on explicit subsets at 19. The full all-element, all-field trace witness or an equivalent bound is open."),
    "G14": (ARITHMETIC, "Bound the terms at primes above P and the excess beyond the first R layers for the full signed kernel on the same moving pages. Alternate detecting primes change the group being measured."),
    "G17": ("finite-window.md|mod-four.md|moving-classes.md|cusp-determinant.md", "Produce the uniform arithmetic and geometric estimates on one eligible index at each scale, or the fixed observable on arbitrarily late power windows for all exponents above one half. The exact square-root estimate on bounded conductor-one windows does not establish that quantifier."),
    "G31": (SLOPE+"|period-verdict.md", "On every moving chain supply the signed global Petersson determinant/height in the required rank and error budget. The normalized finite period and the archimedean terminal norm now refer to the actual realization. A high-rank integral subspace with the required short exterior vector suffices for the specified determinant branch."),
    "G49": (PERIOD, "Locally derived on an admitted host with its original frame and allowed retwists. The same-character finite oscillator, rational pull, descended kernels, integral row/column maps and embedded period agree. The existence and uniform bounds on moving hosts belong to G17, G31, J16, J18 and J20."),
    "J09": (ARITHMETIC+"|"+TRACE, "Pass the full surviving sign and the all-mark trace inequality through the every-character endpoint. The positive example and its modular packets supply a restricted instance."),
    "J12": (ARITHMETIC, "Give one threshold before the subsequent field pair and all coefficient primes. The proved range includes all requested weights but truncates primes and depths."),
    "J14": (ARITHMETIC+"|two-mark-budget.md", "Sum the large-prime tail and the deep layers for every eligible field. At conductor 301 the original length at 19 is exactly known at every positive weight congruent to 6 modulo 18."),
    "J16": ("finite-window.md|mod-four.md|moving-classes.md|cusp-determinant.md", "Supply the selected family's uniform arithmetic and geometric premises at the arbitrarily late windows required by the fixed-character deduction."),
    "J18": ("period-verdict.md|inverse-period.md|cusp-determinant.md|integral-slice.md", "On the same grid as the arithmetic construction prove the uniform covolume estimate. The admitted-grid separation and the literal period can be used there once supplied."),
    "J20": (SLOPE+"|period-verdict.md", "Control the signed Petersson degree over the same moving family. Fiberwise determinant isometries, finite period valuations and the branching norm are established; all higher finite jet indices reduce to the weight-zero residue degree and frame heights. The signed weight-zero and Petersson estimates remain."),
}


def make():
    with (PREVIOUS/"ledger.csv").open(encoding="utf-8-sig",newline="") as f:
        old=list(csv.DictReader(f))
    rows=[]
    for r in old:
        evidence, scope=updates.get(r["id"],("", "Prior derivation and scope retained."))
        rows.append(r|{"v33":"derived" if r["id"]=="G49" else r["v32"],
                       "v33_scope":scope,"v33_evidence":evidence})
    assert set(updates)=={r["id"] for r in old if r["v32"]=="open"}
    with (HERE/"ledger.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    score={k:dict(Counter(r["v33"] for r in rows if r["kind"]==k)) for k in ["operation","junction"]}
    score.update(conditional_exports=5,independently_reconstructed_end_to_end=0,
                 new_inventory_ids=0, pending_individual_dispositions=0)
    (HERE/"scoreboard.json").write_text(json.dumps(score,indent=2)+"\n",encoding="utf-8")
    table=["# Edition 3.3 · complete operation and junction ledger",
           "", "The 100 rows keep their original identifiers, producer and consumer, historical matches, credit and prior decisions in the accompanying CSV. Edition 3.3 changes one local decision, G49. Every outstanding row below has a specific mathematical obligation. Five exports have conditional analytic derivations. The common arithmetic and geometric input remains open.",
           "", "## Operations and joins examined in this edition",""]
    for r in rows:
        if r["id"] not in updates:
            continue
        reports=", ".join("["+f.removesuffix(".md").replace("-"," ")+"]("+f+")"
                          for f in r["v33_evidence"].split("|"))
        table += [f"**{r['id']} · {r['name']} · {r['v33']}.** {r['v33_scope']} {reports}",""]
    table+=["## The full register","",
            "| ID | Method or junction | Edition 3.2 | Edition 3.3 |",
            "| --- | --- | --- | --- |"]
    for r in rows:
        name=r["name"].replace("|","\\|")
        table.append(f"| {r['id']} | {name} | {r['v32']} | {r['v33']} |")
    table+="","[Previous full ledger (workspace edition) · Prior historical comparisons (workspace edition)",""]
    (HERE/"ledger.md").write_text("\n".join(table),encoding="utf-8")
    print(json.dumps(score))


if __name__=="__main__":
    make()
