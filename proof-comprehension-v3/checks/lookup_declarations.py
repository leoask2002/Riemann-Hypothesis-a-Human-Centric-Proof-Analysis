"""Look up a V3 source location by numeric ID or exact name, or audit all catalogue locations."""
import argparse
from collections import Counter
import csv
import gzip
import json
from pathlib import Path
from urllib.parse import quote

from verify_cones import PUBLIC, RELEASE, sha256


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    defaults = Path(__file__).resolve().parent
    parser.add_argument("--catalog", type=Path, default=defaults / "scoped-declarations.tsv.gz")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--id", type=int)
    mode.add_argument("--name", help="Search for the full, case-sensitive Lean name")
    mode.add_argument("--check-inventory", type=Path, help="Original source_audit/files.tsv")
    parser.add_argument("--save-report", type=Path, help="Write the inventory audit to this JSON file")
    args = parser.parse_args()
    fallback = json.loads((defaults / "generated-locations.json").read_text(encoding="utf-8"))
    generated = {r["id"]: r for r in fallback["entries"]}
    accounted_generated = set()
    locs = {}
    census = Counter()
    visited_files = set()
    previous = -1
    found = 0
    if args.check_inventory:
        with args.check_inventory.open(encoding="utf-8", newline="") as inventory:
            for row in csv.DictReader(inventory, delimiter="\t"):
                path = row["archive_path"]
                if path.startswith("lean/src/") and path.endswith(".lean"):
                    locs[path[9:]] = int(row["physical_lines"])
    with gzip.open(args.catalog, "rt", encoding="utf-8", newline="") as data:
        for row in csv.DictReader(data, delimiter="\t"):
            node = int(row["id"])
            if args.check_inventory:
                if node <= previous:
                    raise ValueError(f"Repeated or unordered ID {node}")
                previous = node
                file = row["file"]
                if node in generated:
                    generator = fallback["generator"]
                    template = generated[node]
                    if not (row["name"] == template["name"] and row["kind"] == "generated"
                            and int(row["line"]) == 0 and file == generator["file"]
                            and 1 <= generator["line"] <= locs.get(file, 0)
                            and 1 <= template["template_line"] <= locs.get(template["template_file"], 0)):
                        raise ValueError(f"Inconsistent generation-site fallback for {node}")
                    accounted_generated.add(node)
                elif not 1 <= int(row["line"]) <= locs.get(file, 0):
                    raise ValueError(f"Missing archive location for {node}: {file} line {row['line']}")
                depths = {bit: int(row[f"distance_bit_{bit}"]) for bit in PUBLIC}
                marked = [bit for bit, depth in depths.items() if depth >= 0]
                if not marked or sum(marked) != int(row["target_mask"]):
                    raise ValueError(f"Bit mask inconsistent with distances for {node}")
                if min(depths[bit] for bit in marked) != int(row["min_distance"]):
                    raise ValueError(f"Nearest distance inconsistent for {node}")
                visited_files.add(file)
                census[row["kind"]] += 1
            elif node == args.id or row["name"] == args.name:
                row["targets"] = [name for bit, name in PUBLIC.items() if int(row["target_mask"]) & bit]
                row["source"] = ("https://github.com/leanprover-community/riemann-hypothesis/blob/"
                                 f"{RELEASE}/src/{quote(row['file'])}#L{row['line']}")
                if node in generated:
                    row["source"] = fallback["generator"]["url"]
                    row["source_kind"] = "macro invocation"
                    row["template_source"] = generated[node]["template_source_url"]
                    row["generator_implementation"] = fallback["elaborator"]["url"]
                print(json.dumps(row, ensure_ascii=False))
                found += 1
                if args.id is not None:
                    break
    if args.check_inventory:
        if accounted_generated != set(generated):
            raise ValueError("Unaccounted generated rows in locator evidence")
        receipt = {"checks": "Sorted unique IDs, nonempty target mask, five target distances, "
                              "minimum distance, mapped release-relative source path and physical line bounds.",
                   "catalog_sha256": sha256(args.catalog), "inventory_sha256": sha256(args.check_inventory),
                   "original_source_files": len(locs), "catalog_files": len(visited_files),
                   "verified_catalog_rows": sum(census.values()), "kinds": dict(sorted(census.items())),
                   "literal_declaration_lines_in_range": sum(census.values())-len(accounted_generated),
                   "generated_rows_with_original_line_zero": sorted(accounted_generated),
                   "generator_and_original_template_locators_verified": len(accounted_generated),
                   "unresolved_location_or_mask_errors": 0,
                   "scope_limit": "A valid physical location gives a source anchor; it does not "
                                  "independently identify a proof term or establish its mathematical interpretation."}
        raw = json.dumps(receipt, indent=2, ensure_ascii=False)
        if args.save_report:
            args.save_report.write_text(raw+"\n", encoding="utf-8")
        print(raw)
    elif not found:
        raise SystemExit("No matching ID or name in the union of the five audited target cones")


if __name__ == "__main__":
    main()
