"""Adversarial transfer tests on the 68 archived leads, without inheriting scores."""
from collections import Counter,defaultdict
from pathlib import Path
import sys
from hashlib import sha256
import csv
from junctions import read
from junctions import write as search

# In source order. I pinpoints an ingredient to verify. B carries a quantitative
# balance. P records a weaker structural analogy. These are editorial screens.
PAIRS="""
J01 I Orders add at a common zero. Recover the chosen generator with positive real weight and its pointwise prime-sum identity. | P Holding a character fixed during norm relations gives no occurrence with positive multiplicity among the factors of the target series.
J02 I An exponential slack is chosen from a forbidden point. It must also lie below all three geometric cutoffs and pay the coefficient nine before the window. | I A power loss fits under a competing exponent. Obtain one loss for the family, the host and the whole interval before choosing its start.
J03 I Nonprincipal values at one handle only one point. The principal modulus-one library value and the real residue sign still need checking upstream. | I Zeta supplies the modulus-one boundary away from the pole. The nonprincipal family and the value assigned at one are separate inputs.
J04 I The truncated transform gives a prime-power weight. Derive the ramp factor 1/(s(s−1)) and the specified principal subtraction on the same domain. | I The logarithmic derivative records multiplicity. Retain the centered ramp and positivity of the combined coefficients after the principal term is removed.
J05 I The signed comparison can be reweighted at the integral step. Establish the two normalized coefficients at one order, uniform in height, and pay both tails. Check the v4 locator. | I The small positive part is relevant to the sign. Reproduce the finite inequality with one real companion and one complex moment before passing to limits.
J06 I Two exterior bounds remain useful. Place the gamma peak by a single integer order in the admitted band at the supplied width. | I Gamma concentration alone gives no exponentially tilted exterior bounds under the allowed growth for both tails at that exact order.
J07 I The open pole cell gives unique dominance. Find one on the permitted vertical line while controlling the separate real-axis term. | I Subtracting a dominant pole supplies the coefficient estimate. The radius must work after displacement for the competing real moment as well.
J08 I Two evaluations at one parameter are pertinent. Check the order chosen by the window, its lower bound U and the strict exponential margin after constants. | I The exponential contradiction uses a subsequence. Arbitrarily large favorable orders need not meet the particular window supplier's orders.
J09 I A congruence gives an unramified extension in a specified eigenspace. It does not produce the same normalized polarized row at every mark with quantitative lengths. | I Local compatibility for one global representation requires its stated regularity. Verify the exceptional and above-prime cases and the same quantitative obstruction.
J10 I A fixed character acts after field extension. Identify the prescribed pullback, conductor and generator through the four simultaneous tests. | P Norm lifts encoding squared roots do not recover the distinguished primitive generator from its kernel. Different powers can agree on the kernel.
J11 I Simultaneous constraints on auxiliary primes survive. Supply growth boxes, linked primes and both weighted twists at the scale passed to the window. | I A short-interval count averaged in the moduli does not by itself select the required linked pair in each box with both twist estimates.
J12 P One length cap before varying a finite scheme has the right quantifier order. The coefficient-prime sum and even finiteness of each strict kernel are different claims. | I Duality identifies finite kernels. Bound the logarithmic sum uniformly over finite prime sets and changing fields for all required negative twists.
J13 I A divisible cross-difference gives uniqueness. Repeat it for the full list of twists with a uniform cap before removing all scale bands. | I A common empty annulus is relevant to simultaneous avoidance. Supply the bounded-twist uniqueness and prescribed late multiplicative width.
J14 I Adding complementary estimates on one scale is useful. Reassemble the two odd lengths and the dyadic term with their actual depth weights on one interval. | I Fixed-weight special-value and root-of-unity factors leave the changing-weight sum and the simultaneous interior and exterior bounds unverified.
J15 P Rescaling a cap together with spatial estimates gives no dyadic exponent or common host. Check the transformed interval and constant as well. | I Keeping a determinant estimate under grid rescaling preserves one constraint. Recover the same frame, interval endpoint and power cutoff together.
J16 P A positive-density intersection suffices for choices in degree. The required varying design must live over this one arithmetic pair throughout the late interval. | I Place supply and torsion control concern one field. Match the fixed-character dyadic fields to all native hosts and verify the uniform estimates there.
J17 I Averaging preserves the class and permits integration. Show that both model axes vanish and determine the scalar of the normalized match on the actual quotient. | I Common kernels give proportionality. Verify the matching relation on the tested representatives, then multiply by the model-integral scalar.
J18 I A kernel's maximal minors control that same lattice. Transport the actual evaluation, signed degree and linked estimates at one comparison parameter. | I Successive minima for sections address small vectors. Check the integral kernel, its covolume and the requested functional inequality with identical row data.
J19 I Simultaneous field choices are relevant. Here the estimate must hold for every permitted index so it can be used at the geometry-selected one. | P Checking two representations at common places does not instantiate a universal family at a separately selected index with the same image identity.
J20 B Local vanishing gains enter a signed global slope bound for one map. Supply the integral period, all frame changes and uniform height along this family. | B Divisibility gains compete with larger columns. Test the same normalized lattice map at every linked slot, retaining the correction to the determinant argument.
J21 I Matching a theta coefficient to a degree fixes a normalization. Verify both transports of the finite indexing sets and the log factors for each translate. | I Inertia averaging identifies the arithmetic side. The geometric side still has to have precisely that scale and translation.
J22 I Quotient projection leaves selected characters. Identify the exact annihilator and verify the surplus absorption from the host estimate for each extra character. | B Balancing amplifier mass against decay illustrates the cost. The operative count is 4o on this quotient and each surviving term needs its own bound.
J23 I Late intervals obstruct a uniform upper bound. Supply a whole good interval beyond all cutoffs before making pointwise choices within it. | P One field per degree does not imply contiguous real intervals in a fixed family. Arbitrarily late isolated successes can leave gaps.
J24 I Nonzero removed Euler factors on the open strip address level transfer. Extend to the full requested right half-plane, carrying the nonprincipal guard at one to the inducer. | I Strip equivalence uses functional symmetry. It leaves the guarded change-of-level identity outside the strip to be checked.
J25 I Completed reflection with the dual character supplies the central step. Descend the same zero first and verify the original gamma denominator in the open strip. | I Archimedean factors locate trivial zeros. Check primitivity under inversion, the conductor descent and the denominator actually eliminated in the released term.
J26 I Completed symmetry handles reflection. Verify the particular zero convention at zero, the excluded pole and exactly the negative even exceptions of the ordinary function. | P Critical-line normalization alone cannot exclude any off-strip zeros or identify the exceptional indices of the ordinary zeta function.
J27 I All-character strip equivalence supplies a mathematical implication. Trace the five different predicates, shared zeta term and discarded projection explicitly. | I A conditional bound on real parts under a distinct-zero assumption leaves the reflection and zeta branches as well as the typed assembly unaccounted for.
J-Aζ I Subtracting residue terms regularizes the error. Compute the derivative of the filled product at one and compare with the separately assigned zeta value. | I Completion removes the pole. Check the derivative of this particular normalization and transfer of the actual zero predicate at one.
J-log I Logarithmic substitution gives the right integration variable. Keep the same centered family and justify normalized high derivatives at both centers. | I Logarithmic weights arise by differentiation. Identify the ramp after centering and continuation and keep the identical order at the signed comparison.
J-native I Finite quotient projection is relevant. It does not show both inclusions of the native image for the frame fixed by geometry. | P Fixing realizations for periods does not identify the projected finite set or specialize the estimate at its chosen witness.
J-local I A completion supplies the local field. Verify the reciprocity normalization and both compatibility cases for the same polarized row. | I Local comparison at the coefficient prime has weight hypotheses. Check the other places and transport the same normalization through the released local data.
J-Eis I Continuation supplies an evaluated normalized series. Match the chosen section, splitting, measure and distinguished functional including the boundary multiplier. | I The regularized identity includes a correction. Show which term remains at equal rank and transport both actions to the admitted release model.
J-toric I A cusp expansion controls coefficients. Recover the bad-prime period denominator with the same valuation before entering the slope bound. | B Signed local gains and archimedean costs enter a single slope inequality. The required period normalization at the noninvertible primes remains to be supplied.
J-frame P Simultaneous comparison of regulator and integral data does not transport a dependent admission predicate along the specific frame equality. | P Simultaneous existence on one field does not identify the rank producer's frame with the original one or preserve its projected lattice and valuations.
"""


def run(base,out):
    out.mkdir(parents=True,exist_ok=True)
    if not (base/"junction-search.csv").exists():
        search(base)
    specs={r["id"]:r for r in read(base/"history-junctions.csv")}
    assert sha256((base/"junction-search.csv").read_bytes()).hexdigest()=="15943e7a10408714909d67db2f04c0f0b907f91524862c26aae3a04a8bda3e16"
    leads=read(base/"junction-search.csv")
    rows=[]
    targets=defaultdict(list)
    for r in read(out/"crosswalk.csv"):
        targets[r["junction"]].append(r["declaration_id"])
    assert set(specs)==set(targets)
    for line in PAIRS.strip().splitlines():
        key,pair=line.split(" ",1)
        for i,entry in enumerate(pair.split(" | "),1):
            src=leads[len(rows)]
            part,reason=entry.split(" ",1)
            assert part in {"I","B","P"} and (key,str(i))==(src["junction"],src["lead"])
            assert src["target_use"]==specs[key]["contract"] and src["independent"]=="unverified"
            rows.append(dict(junction=key,lead=i,screen=part,unresolved=reason,
                        local=specs[key]["status"],target_ids=" ".join(targets[key]),
                        **{k:src[k] for k in ("origin_id","pool","slot","source_date","date_basis",
                           "passage","url","inference_at_origin","limit_at_origin","target_test",
                           "target_use","independent")},whole="unverified",
                        amendment=("Mahatab and Mukhopadhyay v4, Theorem 3.4, after (14), p. 13 per reconstruction-v2. See analytic-checks.md."
                                   if (key,i)==("J05",1) else "")))
    assert len(rows)==68 and len({(r["junction"],r["lead"]) for r in rows})==68
    with (out/"junction-review.csv").open("w",newline="",encoding="utf8") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    assert read(out/"junction-review.csv")==[{k:str(v) for k,v in r.items()} for r in rows]
    print(Counter(r["screen"] for r in rows))
    print(Counter(sum(r["screen"]!="P" for r in rows if r["junction"]==j) for j in specs))
    print("Pattern only",[j for j in specs if all(r["screen"]=="P" for r in rows if r["junction"]==j)])
    print(len({r["url"] for r in rows}),"distinct URLs")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run(*map(Path,sys.argv[1:]))
