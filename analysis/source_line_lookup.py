"""Look up a line in the released Lean source. Uses Python's standard library."""
import argparse
import csv
import io
import json
from pathlib import Path
import zipfile


def read_table(archive, member):
    with archive.open(member) as stream:
        with io.TextIOWrapper(stream, encoding="utf-8", newline="") as text:
            yield from csv.DictReader(text, delimiter="\t")


def canonical_path(value):
    value = value.replace("\\", "/").removeprefix("./")
    if value.startswith("lean/src/"):
        return value
    if value.startswith("src/"):
        return "lean/" + value
    if value.endswith(".lean"):
        return "lean/src/" + value
    return "lean/src/" + value.replace(".", "/") + ".lean"


def lookup(folder, value, line):
    path = canonical_path(value)
    with zipfile.ZipFile(folder / "source-line-navigation.zip") as navigation:
        entry = next((item for item in read_table(navigation, "modules.tsv")
                      if item["archive_path"] == path), None)
    if entry is None:
        raise ValueError(f"Unknown Lean source path or module {value!r}")
    if not 1 <= line <= int(entry["physical_lines"]):
        raise ValueError(f"Line must be between 1 and {entry['physical_lines']}")
    with zipfile.ZipFile(folder / entry["part"]) as archive:
        hit = next(row for row in read_table(archive, "intervals.tsv")
                   if row["file_id"] == entry["file_id"]
                   and int(row["first_line"]) <= line <= int(row["last_line"]))
        ids = set(hit["decl_csv_rows"].split(",")) - {""}
        matches = [r for r in read_table(archive, "declarations.tsv")
                   if r["decl_csv_row"] in ids] if ids else []
    if len(matches) != len(ids):
        raise ValueError("The declaration dictionary is incomplete")
    return {"path": path, "physical_line": line, "partition_interval": hit,
            "decls": matches}


if __name__ == "__main__":
    main = argparse.ArgumentParser(description=__doc__)
    main.add_argument("module_or_path")
    main.add_argument("line", type=int)
    main.add_argument("--folder", type=Path, default=Path("."),
                      help="folder containing the navigation ZIP and the required numbered ZIP")
    args = main.parse_args()
    print(json.dumps(lookup(args.folder, args.module_or_path, args.line),
                     ensure_ascii=False, indent=2))

