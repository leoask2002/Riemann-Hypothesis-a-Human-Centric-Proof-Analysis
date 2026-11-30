"""Export the row-level historical decisions with their original release anchors."""
import csv
import json
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
NOTION = "[workspace reference]"
G_GROUPS = ["ea9bcdeae4656d47dd", "959882fabd5dd0fe9b", "a099efe81ecfcc97f4", "2e8e2cf6b8a5fdc5d2"]
A_GROUPS = ["b2b35cd27a274d4c30", "4e9166f7bb9686e73b", "e99af2f3b6049c6cb6"]
J_GROUPS = ["f0bdb6dfd63972d24b", "c9ae29fa8ef3161097", "f7846ef500a8bf9294"]
SPECIAL = {
    "G01": ("derived", "6c9e87e738ba898e8c", "Pull the fixed primitive character back through the level quotient and identify the four kernel conditions under the chosen cyclotomic host."),
    "G10": ("open", "13897cce72b1cc5e7d", "The odd, dyadic and exceptional contributions recombine on one obstruction. The uniform comparison to the selected two-adic layer and the exceptional-center estimate remain open."),
    "G12": ("derived", "2cb321d34022365778", "A uniform bound on the number of exceptions leaves a whole late interval on which each exceptional h with h≤x^Ct already satisfies h≤x^η. The forbidden middle range is avoided at every scale. Transport both endpoints to the required window."),
    "G14": ("open", "9e94f9f319fe12fdb8", "The coefficient-prime partition and its sum close with uniform constants. The joint orbit budget and the interior layer-to-obstruction estimates remain open."),
    "G17": ("open", "de9232f3519e329291", "Fix the family and exponent. Specialize the uniform arithmetic assertion to the geometric index selected at each scale and transport its native finite set. The simultaneous supply of eligible hosts and the uniform arithmetic estimates for them remain open."),
    "G21": ("open", "93bd09e664caa54dc5", "An invariant functional descends to the coinvariant quotient. Producing a rapidly decreasing representative with the exact same quotient class for all the tested functionals remains open."),
    "G22": ("open", "adb11ed81926805e3e", "Surjectivity and the two axis-kernel comparisons give an injective equivariant graph operator. Dixmier makes it a nonzero scalar on the irreducible complex representation of at most countable dimension. The concrete global matching and kernel hypotheses remain open."),
    "G31": ("open", "6a8e17d67072af3607", "One local congruence, admissible ranks, four normalized errors, density loss and surplus-character contribution yield exponent 1/2+9ε. The uniform gain and height cost on one chain with all required period data remain open."),
}
ADDITIONS = [
    ("R01", "Coordinatewise localization of a finite free lattice", "derived", 773447, 66978, "66bcb3e3d5db8b416c", "Choose one coordinate denominator at a time and clear their finite product. The resulting equivalence is used by the successor-coordinate and extension calculations."),
    ("R02", "Common denominator in the twelfth-power toric period", "open", 232335, 254339, "bf9b60ea388598b6a5", "Given the prescribed local valuations the Picard sum and common denominator close. The exact local valuation at bad primes, in the same period normalization, remains open."),
    ("R03", "Determinant units from germs in local frames", "derived", 213414, 213415, "66bcb3e3d5db8b416c", "Restriction and germ maps preserve units. Glue the inverses by uniqueness to obtain invertibility on the chart, as required for determinant-bundle transition maps."),
    ("R04", "Cayley transfer for a unitary centralizer", "derived", 105004, 105008, "66bcb3e3d5db8b416c", "Choose a scalar away from the finite spectrum; commute with the Cayley transform to commute with skew elements. A unit skew scalar and invertibility of two give the full matrix algebra."),
    ("R05", "Full residual matrix span over the original residue field", "derived", 318097, 557167, "dab43ccb7c05d55a97", "Apply density after scalar extension to an absolutely irreducible residual summand and descend the matrix-span dimension to its residue field. The large nonexceptional coefficient-prime branch consumes this conclusion."),
]

def read(name):
    return json.loads((HERE / (name + ".json")).read_text(encoding="utf-8"))

def source(n):
    return f"https://github.com/leanprover-community/riemann-hypothesis/blob/{PIN}/src/{n['file']}#L{n['line']}"

def save(name, rows):
    with (HERE / name).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def main():
    decisions = dict(SPECIAL)
    for i, (key, status, history, bridge, limit) in enumerate(read("geometric-decisions")):
        group = 0 if i < 8 else 1 if i < 14 else 2 if i < 21 else 3
        decisions[key] = ({"closed":"derived", "open":"open", "scope":"scope"}[status], G_GROUPS[group], bridge + " " + limit)
    for row in read("analytic-reconstruction"):
        number = int(row["id"][1:])
        group = 0 if number <= 7 else 1 if number <= 15 else 2
        decisions[row["id"]] = ("derived", A_GROUPS[group], row["math"])
    records = []
    def record(key, title, status, frozen, p, c, page, summary, old_card=""):
        records.append(dict(id=key, name=title, decision=status, frozen_bin=frozen,
                            producer_id=p["id"], consumer_id=c["id"], source=source(p),
                            consumer_source=source(c), report=NOTION + page, frozen_card=old_card,
                            summary=summary))
    for item in read("operation-evidence"):
        key = item["id"]
        status, page, summary = decisions[key]
        record(key,item["operation"],status,item["frozen"],item["producer"],item["consumer"],page,summary,item["card"])
    db = sqlite3.connect((HERE.parent / "analysis/results/rankings.sqlite").resolve().as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    def node(i):
        return db.execute("select id, file, line from nodes where id=?", (i,)).fetchone()
    for key, title, status, p, c, page, summary in ADDITIONS:
        assert db.execute("select 1 from edges where prerequisite=? and consumer=?", (p,c)).fetchone()
        record(key,title,status,"",node(p),node(c),page,summary)
    save("operations-v2.csv", sorted(records, key=lambda r: r["id"]))
    routes = {r["junction"]: r for r in read("junction-routes")}
    joins = []
    for i, (name, status, summary) in enumerate(read("junction-decisions")):
        route = routes[name]
        joins.append(dict(id=f"J{i+1:02}", name=name, decision="derived" if status=="closed" else "open",
                          summary=summary, report=NOTION + J_GROUPS[i//9], left_anchor=route["source"],
                          right_anchor=route["consumer_or_second_source"]))
    for line in (HERE / "backward-route.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| J-"):
            continue
        label, summary, result = (s.strip() for s in line.strip("|").split("|"))
        key, name = label.split(" · ", 1)
        joins.append(dict(id=key, name=name, decision="derived" if result.startswith("Derived") else "open",
                          summary=summary, report=NOTION + "b18954e57d84e5a575",left_anchor="",right_anchor=""))
    save("junctions-v2.csv", joins)

if __name__ == "__main__":
    main()
