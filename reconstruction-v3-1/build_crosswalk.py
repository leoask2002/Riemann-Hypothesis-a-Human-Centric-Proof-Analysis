"""Append the follow-up decisions to the original records in their original order."""
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "reconstruction-v3"
ROWS = {
    "G06": ("derived", "The seed, simultaneous spectral approximation and definite rank change now meet at coreAll_of.", "", "congruence-review|congruence|rank|rank-review"),
    "G08": ("open", "Integral stabilization in the dyadic field tower holds simultaneously in the weight at a fixed pair and coefficient prime. Exact finite-input cohomology has a stopping certificate.", "Give thresholds before the moving pair and the arbitrary set of coefficient primes, with the required size for the surviving sign.", "arithmetic|tower-review|finite-test"),
    "G13": ("open", "One integer controls the ordinary trace factors before the coefficient prime is chosen. Marking gives a finite signed cocycle and the cotangent and mixed-orbit comparisons are derived at their explicit algebraic hypotheses.", "Realize the arithmetic model and its mixed-orbit and valuation hypotheses on the moving fields, with one bound for the surviving sign in OneCharU_s.", "trace|trace-review|arithmetic|tower-review|finite-test"),
    "G14": ("open", "All odd primes on the original page are controlled on the old summand at low weights, uniformly in the pair. A full numerical window estimate holds with the pair and a finite set of primes fixed in advance.", "Control the complementary dyadic characters and full weight range for every prime on a single window chosen after the pair and before the prime set.", "old-classes|arithmetic|tower-review"),
    "G17": ("open", "The combined cyclic observable has positive prime-power coefficients. Fourth-power samples or their weighted positive sum suffice at the analytic endpoint; two finite examples are certified.", "Produce the common bound at the prescribed family or on the entire required mesh of arbitrarily late windows for every fixed primitive character.", "window|numerical-window|tower-review|chain"),
    "G25": ("open", "The bottom test and downward span are derived at the given depth pre-step. The full-rank BF and FB transfers include the same residual line, continuous rapidly decreasing rows, single finite support strip and exact level fixation at the prescribed standard rungs.", "Identify the normalized global doubling pairing on every source summand with the adjoint using that particular finite test. Obtain the nonzero higher pair for each required input and assemble weak separation on the original grid.", "grid|grid-review|grid-ascent|grid-ascent-review|grid-kernel"),
    "G31": ("open", "The adjacent determinant weight cancels. The normalized fourfold transfer is primitive at both embeddings over each distinguished split prime on the fixed original isometry.", "Bound the signed divisibility and the integral Petersson slopes, derivative/evaluation losses and word-dependent heights uniformly along one admitted chain.", "chain|jet|jet-calibration|jet-calibration-review"),
    "G49": ("open", "The coefficient twist is integral in the normalized model and isometric in its Fock norm; the neighboring base signature rules out a common finite-surjective base cover.", "Identify a simultaneous rational period/evaluation lattice for all moving columns and control the inverse comparison at its actual places.", "chain|jet|grid"),
    "J09": ("open", "The original G06 congruence and rank-change construction now supplies the earlier Galois row.", "The later every-character endpoint uses the independent moving-field, opposite-sign obstruction bound.", "congruence-review|rank-review|tower-review"),
    "J12": ("open", "Each fixed page budget is a finite all-odd-prime calculation, and a fixed pair/finite set has quantitative windows.", "Interchange the currently dependent constants only by a valid estimate for the selected field and all coefficient primes.", "arithmetic|finite-test|tower-review"),
    "J14": ("open", "The old low-weight part fits the exact exponential budget and the finite-prime whole-window version is derived.", "Supply estimates at the growing pages for the remaining sign and weights simultaneously over all primes.", "old-classes|arithmetic|tower-review"),
    "J16": ("open", "The quantifier join and an alternative finite mesh at the exact analytic observable are derived.", "Obtain uniform same-index arithmetic and geometric estimates throughout an unbounded sequence of windows, or prove the sampled alternative.", "window|numerical-window|tower-review|chain"),
    "J18": ("open", "CM critical values and finite Artin twists give both ratio field projections. The original standard BF and FB rungs now supply their single finite support strip and exact level fixation for period transfer.", "Provide the bottom norms, finite phase and jet data, the common grid realization and the required geometric estimate on that same comparison object.", "grid|grid-review|grid-ascent|grid-ascent-review|grid-kernel|chain"),
    "J20": ("open", "On the primitive normalization the split-prime raw derivative loses at most (rank + derivative order) times the conjugate-prime valuation. The ordinary flag sum gains divisibility at the identity pair for completely split distinguished primes in Pr.vGs.", "Carry the signed period, height and evaluation comparisons through all other frames and both terminal couplings on a single admitted chain.", "chain|jet"),
}

EXTRA_REPORTS = {
    "G13":"selmer-cotangent|orbit-length|orbit-length-review|framed-model|framed-model-review|framed-model-check",
    "G14":"trace|trace-review|selmer-cotangent|orbit-length|framed-model|framed-model-review|framed-model-check",
    "G17":"splitting-primes|fractional-primes",
    "G25":"grid-kernel-review|grid-orbit|grid-orbit-review|grid-level-review",
    "G31":"chain-height|chain-height-review",
    "G49":"jet-calibration|jet-calibration-review|chain-height|chain-height-review",
    "J12":"trace|trace-review|selmer-cotangent",
    "J14":"trace|trace-review|orbit-length",
    "J16":"splitting-primes|fractional-primes",
    "J18":"grid-kernel-review|grid-orbit|grid-orbit-review|grid-level-review",
    "J20":"jet-calibration|jet-calibration-review|chain-height|chain-height-review",
}

def write_csv(name, rows):
    with (HERE/name).open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def build():
    crosswalk=[]
    totals={}
    for table in ("operations","junctions"):
        with (OLD/f"{table}-v3.csv").open(encoding="utf-8-sig",newline="") as f:
            source=list(csv.DictReader(f))
        for row in source:
            key=row["id"]
            new, result, obligation, docs=ROWS.get(key,(row["v3_decision"],"Version 3 adjudication retained.","",""))
            if key in EXTRA_REPORTS:
                docs += "|" + EXTRA_REPORTS[key]
            assert (key in ROWS)==(row["v3_decision"]=="open")
            row.update(v31_decision=new,v31_deduction=result,v31_open_implication=obligation,
                       v31_reports="|".join(doc+".md" for doc in docs.split("|") if doc))
            if key in ROWS:
                crosswalk.append(dict(id=key,decision=new,v3_anchors=row["v3_pinned_anchor_ids"],
                                      deduction=result,unresolved=obligation,reports=row["v31_reports"]))
        totals[table]=dict(Counter(r["v31_decision"] for r in source))
        write_csv(f"{table}-v31.csv",source)
    write_csv("open-crosswalk.csv",crosswalk)
    assert len(crosswalk)==len(ROWS)==14
    with (OLD/"additional-operations-v3.csv").open(encoding="utf-8-sig",newline="") as f:
        additions=list(csv.DictReader(f))
    additions.append(dict(id="R07",status="derived",name="Bound the weight-minus-one cotangent length by valuations at mixed orbits",
        original_denominator="Supplement to the frozen 63 and the version-three 64",
        producer_ids="475433 475689",consumer_ids="511795 500574 499756 502100",
        input="Complete DVR, integral graded algebra, marked point, equations of weights -2,-1,0,1,2, smooth and rigid mixed-locus conditions M1--M5.",
        output="One representative of each mixed orbit, finite cotangent length and at most twice the sum of valuations of a at its representatives.",
        derived="Closed at M1--M5. Smith reduction, two sign cones and the leading trigraded lattice give lower multiplicity 2^(r+r') times the length. The generic mixed orbits give upper multiplicity 2^(r+1+r') times the valuation sum.",
        outstanding="No open step in the algebraic implication. Construct its arithmetic model and verify M1--M5 at every actual application under G13.",
        alternate="Finite flat determinant and an explicit standard mixed chart. A characteristic-zero enumeration alone misses vertical torsion.",
        whole_operation_precedent="No whole-operation antecedent established for the exact weighted mixed-orbit bound.",
        author_credit="No source-specific author attribution established for this inequality.",
        source_passages="Pinned MainCotSpan.lean line 32; OrbitVanishingLocal.lean lines 111-119; LinkedUnlE.lean lines 49-60; primary historical passages in orbit-length.md.",
        report="orbit-length.md|orbit-length-review.md",notion_page="[workspace reference]"))
    additions.append(dict(id="R08",status="derived",name="Present a framed Galois deformation ring weight by weight over its local data",
        original_denominator="Supplement to the frozen 63 and the version-three 64",
        producer_ids="475612 475198",consumer_ids="511432 511737 500574 502100",
        input="Odd residual characteristic, a blockwise form, a fixed marked frame, finite local data, a complete weighted base and the stated local lifting and tangent conditions.",
        output="Relative homogeneous generators among the matrix and frame entries and relation counts from the specified framed cohomology in each weight.",
        derived="The integral representation and its homogeneous coordinate kernel follow by testing on finite group algebras for quotients of the weight lattice. The pullback over its universal small extension supplies admissible homogeneous references. The obstruction injection and restoration of the marked identity frame give the required relation counts.",
        outstanding="No open inference in this relative presentation at 475198. The arithmetic application still needs its additional cohomology, orbit and valuation hypotheses.",
        alternate="An ungraded framed-ring construction or testing only residue-field characters does not distinguish every required integral weight.",
        whole_operation_precedent="Two related historical constructions; neither is certified here as the entire integral weighted statement.",
        author_credit="No source-specific attribution established for this assembled operation.",
        source_passages="Mazur 1989 sections 1.2 and 1.6; Kisin 2009 sections 3.2.1--2; Galatius--Venkatesh first public 2016, cited 2018 version, Def 5.4, Example 5.6 and sections 7.3--7.4.",
        report="framed-model.md|framed-model-review.md|framed-model-check.md",notion_page="[workspace reference]"))
    write_csv("additional-operations-v31.csv",additions)
    totals["expanded_operations"]=dict(Counter(totals["operations"])+Counter(r["status"] for r in additions))
    totals.update(release="40e56bab026552e089d7afcfeff08d2defb9c005",conditional_exports=5,
                  end_to_end_historical_exports=0,untested_named_joins=0,
                  new_inventory_candidates=2,version_three_denominator=64,frozen_whole_uses={"2+":34,"1":14,"components":10})
    (HERE/"scoreboard.json").write_text(json.dumps(totals,indent=2)+"\n",encoding="utf-8")
    return totals


if __name__=="__main__":
    print(json.dumps(build()))
