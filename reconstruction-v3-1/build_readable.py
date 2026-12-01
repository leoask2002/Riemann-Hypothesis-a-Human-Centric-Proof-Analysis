"""Render the reviewed row decisions for the native Notion edition."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

def table(name):
    with (HERE/name).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def build():
    reopened={r["id"] for r in table("open-crosswalk.csv")}
    text=["# Reconstruction ledger · decision and first open implication for every reopened row",
          "The version-three inventory had eight open operations and six open junctions. Each appears below in its original order. Two additional operations are recorded after the junctions. The complete CSVs preserve every field of the earlier ledgers, including the whole-operation precedent and author-credit decisions.",
          "Version 3, all 64 operations and 34 junctions (workspace edition) · Version 2, operation and junction ledgers (workspace edition)"]
    for key in ["operations","junctions"]:
        for row in table(key+"-v31.csv"):
            if row["id"] not in reopened:
                continue
            text.append("## "+row["id"]+" · "+row["name"]+" · "+row["v31_decision"])
            text.append(row["v31_deduction"])
            if row["v31_open_implication"]:
                text.append("**Remaining inference.** "+row["v31_open_implication"])
            else:
                text.append("The three inputs at this producer now have derivations at the required local types. The downstream opposite-sign obstruction remains in J09.")
            text.append("Pinned declarations "+row["v3_pinned_anchor_ids"].replace(" "," and ")+".")
            if key=="operations":
                text.append("[Producer]("+row["source"]+") · [Consumer]("+row["consumer_source"]+")")
            docs=row["v31_reports"].split("|")
            for i in range(0,len(docs),4):
                text.append(" · ".join("["+ (HERE/f).read_text(encoding="utf-8").splitlines()[0].removeprefix("# ")+"]("+f+")" for f in docs[i:i+4]))
    extra=table("additional-operations-v31.csv")[-2]
    text+=["## R07 · "+extra["name"]+" · "+extra["status"],extra["input"]+" "+extra["output"],extra["derived"]+" "+extra["outstanding"],
           "The abstract graded inequality is 475689, its proof producer is 475433, and its ordinary model consumer is 511795. At 500574 the release supplies this proof to the ordinary branch; 499756 uses the same theorem on the symplectic branch. Both enter 502100. [Explicit ordinary and other unitary applications, lines 49–60](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean#L49) · [Mixed-orbit derivation](orbit-length.md)"]
    extra=table("additional-operations-v31.csv")[-1]
    text+=["## R08 · "+extra["name"]+" · "+extra["status"],extra["input"]+" "+extra["output"],extra["derived"]+" "+extra["outstanding"],
           "475612 supplies the graded construction at 500574. The specification 475198 is also used by 511432 in constructing the relative model. [Exact relative presentation](framed-model.md) · [Integral obstruction and local conditions](framed-model-review.md) · [Second reading](framed-model-check.md)"]
    (HERE/"rows.md").write_text("\n\n".join(text)+"\n",encoding="utf-8")

if __name__=="__main__":
    build()
