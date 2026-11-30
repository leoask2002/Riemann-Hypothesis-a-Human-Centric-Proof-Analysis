"""Generate the 34-row interface ledger from the frozen ledgers and pinned graph."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sqlite3

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
SOURCE = f"https://github.com/leanprover-community/riemann-hypothesis/blob/{PIN}/src/"
EXPORTS = (1022210, 1022211, 1022212, 1022213, 1022214)
OPEN = {"J09", "J12", "J14", "J16", "J18", "J20"}
SUPPLEMENTS = {
    "J-Aζ": ([519508, 519510], "A03 A04 A05 A16 A20"),
    "J-log": ([519510, 519452, 519482, 519471], "A08 A09 A11 A15"),
    "J-native": ([552444, 552448, 552487], "G17 G34 G35 G49"),
    "J-local": ([546375, 533517, 556496], "G05 G06 G18"),
    "J-Eis": ([655523, 685973, 556496], "G19 G23 G24"),
    "J-toric": ([232335, 254339, 254347], "R02 G29 G30 G31"),
    "J-frame": ([552922, 514617], "G17 G49 G50"),
}
RELATED_OPERATIONS = {
    "J09": ["G06", "G13", "G14"],
    "J12": ["G10", "G14"],
    "J14": ["G08", "R07"],
    "J16": ["G08", "G14", "G31", "G49", "G50"],
    "J18": ["G23", "G31", "G49"],
    "J20": ["G29", "R02"],
}
UPDATES = {
    "J09": (
        [533517, 500724, 500574, 514632, 556496],
        "For every permitted datum and every separating Frobenius mark, "
        "derive a finite pairwise nonisomorphic admissible list with finite normalized "
        "obstruction length Vn and Vn ≤ 2Σρ vℓ(trρ(σ)−tσ). Then retain the same sign "
        "and field in the every-character construction.",
        "At the positive 602/19 datum the four adjoints pay on 2940/3780 abelian coordinates. "
        "The type-II packet at 449 adds one positive-density refinement. Each of 210 other "
        "coordinates has a refinement where all type II and the four adjoints miss. The release "
        "can still use different rank-three systems on those marks.",
        "A positive-density set does not imply all marks. The explicit joint-image obstruction "
        "also rules out finishing this datum by adding further type-II systems to the four adjoints."
    ),
    "J12": (
        [514602, 514704, 552922],
        "After choosing ψ and ε, obtain uniform field-budget thresholds before q,d and the full "
        "set of coefficient primes and weights. The bound must hold on the full admitted E, "
        "not merely for classes carried from a lower layer.",
        "Integral transfer covers d h² ≤ x^(aε), a<4/5. Every weight has strict 2-primary vanishing "
        "on the real dyadic core. Fixed abelian base and odd prime admit one sufficiently high "
        "layer for all weights and depths. The bounded-character estimate transports to actual H.",
        "The moving full field already exceeds the degree-weight transfer range at weight one. "
        "Fixed-base descent, with a cutoff depending on the base and coefficient prime, "
        "does not furnish uniform thresholds for the moving pair."
    ),
    "J14": (
        [500262, 500724, 500574, 511487, 482731, 482677, 474831],
        "Prove a common budget for the full normalized obstruction sums over all coefficient "
        "primes and weights on the same eligible moving field. Supply the unrestricted input "
        "used by VWinAt after the exceptional and complementary sets are combined.",
        "The fixed conductor-301 positive orbit at 19 has normalized length one and its two-mark "
        "scalar bound holds for every permissible pair along the tested progression. "
        "Integral transfer controls inherited terms and fixed-core descent controls its stated range.",
        "A fixed-prime two-mark scalar success does not supply the all-field budget. The marked "
        "representation reconstruction still leaves simultaneous misses at 602/19."
    ),
    "J16": (
        [514704, 552913, 552922, 514617, 514589, 552487, 552448],
        "For fixed ψ, ε and family constants, find arbitrarily late full windows on which, at each x, "
        "the arithmetic estimates hold throughout the eligible family and a geometric i(x) supplies "
        "CoreAtH for the same host and its finite set. Evaluate VVle at the actual H.E.",
        "The rank and field transport, bounded-character estimate and conditional common-index "
        "substitution are checked. The earlier algebraic nonvanishing endpoint gives a fixed-level "
        "window bound above approximately 0.8733458561. It cannot cover ε approaching zero.",
        "Existence of a separately suitable arithmetic host and a separately suitable geometric "
        "host does not force a common one. The density calculation provides no moving-field estimate."
    ),
    "J18": (
        [557958, 559048, 554079, 557088, 557099, 559457, 559311],
        "On the actual grid passed to the definite-side consumer, deliver simultaneous short "
        "integral cusp sections, signed absolute degree-weighted height control and the "
        "normalized covolume comparison.",
        "Weak separating tests, the normalized period, integral harmonic frame, relative "
        "determinant and normalized Bergman estimate are available at their stated inputs.",
        "An abstract equivalent grid or a dense set of bounded point evaluations supplies no "
        "quantitative signed height lower bound for the realized grid."
    ),
    "J19": (
        [514589, 552487, 552448],
        "",
        "Take x past max(x1,x0,xE), pick i from Tied and the closure implication, and pass EAtH "
        "at that same i to core_gm with CoreAtH. This is a checked composition conditional on "
        "the locked family hypotheses.",
        "Two arbitrary existential witnesses do not prove the premise. The existence problem is J16."
    ),
    "J20": (
        [906884, 935564, 181412, 135009, 197453, 554079, 556533, 557088, 557099, 559457, 559311],
        "Uniformly derive the signed height and slope estimates, global fixed-test theta "
        "reproduction, normalized integral jet values and flat comparison on the same admitted "
        "chain. Each quantitative consumer must receive its original normalization.",
        "Relative determinant g_Z≥Bδ_Z(Th_Z−13b), an admitted-cover Bergman bound "
        "log β≤1000(frL)^3, finite-height budget 13,893 A·unitE, and the four normalized error "
        "terms are available. For the actual shifted slope use 253b and retain the norm-square factor two.",
        "A relative lower bound involving h_Z supplies no absolute mean h_Z. The family of "
        "Hermitian projective lines with dense bounded evaluations has normalized Chow "
        "height 1/4−A/2, which tends to −∞."
    ),
}
SUPPLEMENT_DERIVATIONS = {
    "J-local": "Use the same local reciprocity sign, normalized algebraic twist and central "
               "determinant in the polarized row. Geometric Frobenius, rank-one class field theory "
               "and the period comparison yield the same characteristic polynomial and jumps "
               "under the reviewed local hypotheses. See reconstruction-v3/galois-review.md.",
    "J-Eis": "Identify the actual distinguished functional, splittings, compact, induced section, "
              "height, measure and common nonzero scale prior to one-variable continuation. "
              "Uniqueness continues the same normalized family at the reviewed interface. "
              "See reconstruction-v3/theta-spectral.md and residual-decisions.md.",
    "J-toric": "R02 gives the exact bad-prime valuation on the one lattice using the two-ideal "
                "normalization, then passes it through the twelfth-power cutoff and its ceiling. "
                "This is the toric denominator projection, not the full moving theta lattice. "
                "See reconstruction-v3/chain-r02-closure.md.",
}


def read_csv(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8-sig"))


def check_edge(db, prerequisite, consumer, mask):
    edge = db.execute("select kind_mask from edges where prerequisite=? and consumer=?",
                      (prerequisite, consumer)).fetchone()
    assert edge is not None and edge[0] == mask, (prerequisite, consumer, mask)


def route_to_export(db, node_id):
    """Shortest decreasing-distance path. A path is evidence of occurrence."""
    route = [node_id]
    edge_masks = []
    while True:
        row = db.execute("select target_distance, target_mask from scores where id=?",
                         (route[-1],)).fetchone()
        if row is None or not row["target_mask"]:
            return {"ids": [], "masks": []}
        if row["target_distance"] == 0:
            assert route[-1] in EXPORTS
            return {"ids": route, "masks": edge_masks}
        edge = db.execute(
            "select e.consumer, e.kind_mask from edges e join scores s on s.id=e.consumer "
            "where e.prerequisite=? and s.target_distance=? and s.target_mask>0 "
            "order by (e.kind_mask & 2) desc, e.consumer limit 1",
            (route[-1], row["target_distance"] - 1),
        ).fetchone()
        assert edge is not None, route[-1]
        route.append(edge["consumer"])
        edge_masks.append(edge["kind_mask"])


def node(db, node_id):
    row = db.execute(
        "select n.id,n.name,n.file,n.line,s.target_mask from nodes n join scores s using(id) "
        "where n.id=?", (node_id,),
    ).fetchone()
    assert row is not None, node_id
    out = dict(row)
    out["source"] = SOURCE + row["file"] + "#L" + str(row["line"])
    out["nearest_export_path"] = route_to_export(db, node_id)
    return out


def build(db):
    latest = {r["id"]: r for r in read_csv("reconstruction-v3-4-followup/ledger-3-4a.csv")}
    operation_ids = {k for k, r in latest.items() if r["kind"] == "operation"}
    base = read_csv("reconstruction-v3-1/junctions-v31.csv")
    seeds = {r["junction"]: r for r in read_json("reconstruction-v2/junction-routes.json")}
    inherited = read_json("reconstruction-v3-4/routes.json")
    addendum = read_json("reconstruction-v3-4-followup/routes.json")
    assert inherited["pin"] == addendum["pin"] == PIN
    assert len(base) == 34 and len(seeds) == 27
    results = []
    paths = inherited["paths"] | addendum["paths"]
    for item in base:
        key = item["id"]
        active = latest[key]
        seed = seeds.get(item["name"])
        if seed:
            ids = [seed["left"]["id"], seed["right"]["id"]]
            legacy_ids = json.loads(seed["all_original_ids_json"])
            for direction in ("forward", "reverse"):
                pair = seed[direction]
                assert len(pair["masks"]) == max(0, len(pair["ids"]) - 1)
                for u, v, mask in zip(pair["ids"], pair["ids"][1:], pair["masks"]):
                    check_edge(db, u, v, mask)
        else:
            ids, old_operations = SUPPLEMENTS[key]
            legacy_ids = []
        op_ids = [tag for tag in legacy_ids if tag in operation_ids] if seed else old_operations.split()
        op_ids = list(dict.fromkeys(op_ids + RELATED_OPERATIONS.get(key, [])))
        assert set(op_ids) <= operation_ids, (key, op_ids)
        extra, gap, partial, failed = UPDATES.get(key, ([], "", "", ""))
        all_ids = list(dict.fromkeys(ids + extra))
        selected = [node(db, n) for n in all_ids]
        related = {}
        for pair, path in paths.items():
            left, right = map(int, pair.split(">"))
            if left in all_ids and right in all_ids:
                for u, v, mask in zip(path["path"], path["path"][1:], path["type_body"]):
                    check_edge(db, u, v, mask)
                related[pair] = {"ids": path["path"], "masks": path["type_body"]}
        structural_mask = 0
        for witness in selected:
            structural_mask |= witness["target_mask"]
        blocked = list(EXPORTS) if key in OPEN else []
        if key in OPEN:
            assert gap and partial and failed and structural_mask == 31, key
            assert all(w["target_mask"] == 31 for w in selected), key
        reports = {
            "prior_notion": active["prior_report"],
            "reconstruction_v3": item["v3_report_files"],
            "reconstruction_v3_1": item["v31_reports"],
            "reconstruction_v3_4": active["v34_evidence"],
            "reconstruction_v3_4a": active["v34a_evidence"],
        }
        results.append({
            "id": key,
            "name": item["name"],
            "status": active["v34a"],
            "disposition": "constituents_supported_connection_open" if key in OPEN else "checked_local_composition_at_stated_inputs",
            "operation_ids_json": json.dumps(op_ids, ensure_ascii=False),
            "frozen_example_tags_json": json.dumps(legacy_ids),
            "printed_left_right_ids_json": json.dumps(ids),
            "printed_left_anchor": item["left_anchor"] or selected[0]["source"],
            "printed_right_anchor": item["right_anchor"] or selected[len(ids) - 1]["source"],
            "formal_forward_path_json": json.dumps(seed["forward"] if seed else None),
            "formal_reverse_path_json": json.dumps(seed["reverse"] if seed else None),
            "checked_anchors_json": json.dumps(selected, ensure_ascii=False),
            "selected_mediated_paths_json": json.dumps(related),
            "producer_consumer_contract": item["summary"],
            "derivation_or_strongest_partial": partial or SUPPLEMENT_DERIVATIONS.get(key) or
                item["v3_derived_at_stated_inputs"] or item["summary"],
            "first_missing_implication": gap,
            "failed_comparison": failed or item["v3_alternate_route"],
            "affected_exports_under_common_route_json": json.dumps(blocked),
            "evidence_json": json.dumps(reports, ensure_ascii=False),
            "interpretive_scope": "Historical local reading of the interface. Formal anchor "
                                  "reachability alone does not establish matching hypotheses.",
        })
    assert {r["id"] for r in results if r["status"] == "open"} == OPEN
    assert Counter(r["status"] for r in results) == {"open": 6, "derived": 28}
    return results


def verify_interface_obstructions():
    # H_a only satisfies the arithmetic input, and H_g only satisfies the geometric input.
    arithmetic = {"H_a"}
    geometric = {"H_g"}
    assert arithmetic and geometric and not arithmetic & geometric

    # An unweighted lower bound fails to control a differing degree-weighted sum.
    degrees = [1, 99]
    slopes = [100, -100]
    assert Fraction(sum(slopes), 2) == 0
    weighted = Fraction(sum(d * h for d, h in zip(degrees, slopes)), sum(degrees))
    assert weighted == -98

    # The sufficient signed-height cut works even when the summed bound is negative.
    for e in range(1, 6):
        for b in range(1, e + 1):
            for rank_share in range(1, 4):
                lower_degree = -7 * sum(degrees) * (5 * e + 253 * b)
                total_rank = 7 * sum(degrees) * rank_share
                assert Fraction(2 * lower_degree, total_rank) >= -2 * (5 + 253) * e


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, default=ROOT / "analysis/results/rankings.sqlite")
    parser.add_argument("--output", type=Path, default=HERE / "junctions.csv")
    args = parser.parse_args()
    with sqlite3.connect(args.database.resolve().as_uri() + "?mode=ro", uri=True) as database:
        database.row_factory = sqlite3.Row
        rows = build(database)
    verify_interface_obstructions()
    with args.output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps({"rows": len(rows), "open": sorted(OPEN), "derived": 28,
                      "sha256": sha256(args.output.read_bytes()).hexdigest()}))


if __name__ == "__main__":
    main()
