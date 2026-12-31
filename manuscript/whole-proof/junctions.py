"""Join named earlier applications to compatibility tests without inheriting grades."""
import csv
from pathlib import Path
import sys

# Fixed source slots are explicit. An initial @ refers to the comparison
# recorded for the junction itself. These are search leads, never a W by default.
TESTS = """
J01 A06.1 G01.1 | Retain the proposed zero with positive multiplicity in exactly the family used for the prime sum.
J02 A02.2 A02.1 | Fix one epsilon below every geometric and analytic threshold before requesting the late interval.
J03 A16.2 A16.1 | Show the family split at real part one including the value at the pole, then apply the complementary zero-set exclusion.
J04 A03.2 A05.1 | Obtain the centered transform and its principal term for this ramp on the same convergence domain.
J05 A11.1 A11.2 | Bound the complex and real moments at the same order without turning a one-sided estimate into an absolute one.
J06 A10.1 A09.1 | Place the peak and pay both tails from the same allowed order band and width.
J07 A12.1 A13.1 | Preserve a strict nearest-pole gap at the permitted center and control the real-axis competitor.
J08 A15.2 A15.1 | Compare exponential rates after constants along the admissible orders, including their window restriction.
J09 @ G05.1 | Supply the same normalized polarized row at the local and global interfaces, then obtain the quantitative length input at each mark.
J10 G01.2 A07.2 | Prove membership of the original primitive character with its generator and conductor in the chosen field.
J11 G02.1 G03.1 | Realize both prime conditions at the prescribed scale for the pair passed to the arithmetic window.
J12 @ G08.1 | Establish both finiteness and the summed log bound with the threshold fixed before the field and prime set.
J13 G11.1 G12.1 | Use uniqueness for every relevant twist and remove all forbidden bands simultaneously.
J14 @ G14.2 | Sum the dyadic and both odd contributions with the required depth weights on one eligible interval.
J15 G15.1 G15.2 | Retain the window, exponent cap, frame and constant after a single rescaling.
J16 @ G17.2 | Realize the progression, cost and design at the native host chosen at each real scale.
J17 G21.1 G22.2 | Pass the actual matching relation through the quotient and determine the scalar in the normalized integral.
J18 @ G27.1 | Control short sections, signed degree and the evaluation for the same actual kernel lattice and large grid.
J19 G17.2 G25.2 | Apply the universal arithmetic estimate at the index chosen by geometry without changing the family.
J20 @ G31.1 | Control the signed cost and local gains for the same normalized composite over all words and frames.
J21 G32.1 G33.1 | Match the arithmetic and geometric main terms for each translate with all scale factors intact.
J22 G34.1 G35.2 | Identify the exact surviving characters and absorb their separate upper estimates at the chosen scale.
J23 A01.1 G17.2 | Choose a late whole interval beyond all cutoffs before allowing pointwise choices of indices.
J24 A17.1 A21.1 | Pass from a primitive bound to every level and preserve the principal-character exception.
J25 A18.1 A19.2 | Descend and reflect the same zero with the correct inverse character and nonzero denominator.
J26 A20.1 A19.1 | Cover zeros outside the strip with the precise trivial-zero and pole exclusions for this zeta convention.
J27 A21.1 A21.2 | A mathematical equivalence does not demonstrate the actual five typed implementations and the discarded projection.
J-Aζ A04.1 A20.1 | Preserve the derivative at one and transfer the totalized zero predicate to the principal Mellin expression.
J-log A08.1 A08.2 | Carry the centered family, derivative order and center through the logarithmic substitution and continuation.
J-native G34.1 G49.1 | Verify the image equality for the fixed frame and instantiate the bound on that precise witness.
J-local G18.1 G05.2 | Align the reciprocity normalization at each completion with both local cases of the polarized row.
J-Eis G24.2 G23.2 | Preserve the section, measures, boundary factor and distinguished functional in the admitted model.
J-toric R02.1 G30.2 | Keep the actual bad-prime period denominator and valuation through the signed slope comparison.
J-frame G49.2 G17.2 | Transport the admission record along the rank producer's frame equality before extracting the data.
"""


def read(path):
    with path.open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def write(out):
    src = {(r["id"], str(int(r["slot"])) if r["slot"].isdigit() else r["slot"], r["pool"]): r
           for r in read(out / "history-passages.csv")}
    joins = {r["id"]: r for r in read(out / "history-junctions.csv")}
    rows = []
    for item in TESTS.strip().splitlines():
        left, test = item.split(" | ")
        key, *choices = left.split()
        j = joins[key]
        for pos, code in enumerate(choices, 1):
            ref = (key, "1", "route-example") if code == "@" else (*code.split("."), "fixed")
            rec = src[ref]
            assert rec["grade"] != "U" and rec["locator"] and rec["url"]
            rows.append(dict(junction=key, lead=pos, origin_id=ref[0], pool=ref[2], slot=ref[1],
                             source_date=rec["date_as_recorded"], date_basis=rec["date_basis"],
                             passage=rec["locator"], url=rec["url"],
                             inference_at_origin=rec["preserved_or_proposed"],
                             limit_at_origin=rec["limitation"], target_test=test,
                             target_anchors=j["anchors"], target_use=j["contract"],
                             status="candidate only", independent="unverified"))
    assert len(rows) == 68 and {r["junction"] for r in rows} == set(joins)
    assert all(a["junction"] == b["junction"] and a["url"] != b["url"]
               for a, b in zip(rows[::2], rows[1::2]))
    path = out / "junction-search.csv"
    with path.open("w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    assert read(path) == [{k: str(v) for k, v in row.items()} for row in rows]
    print(f"{len(rows)} leads for {len(joins)} compatibility tests")


if __name__ == "__main__":
    write(Path(sys.argv[1]))
