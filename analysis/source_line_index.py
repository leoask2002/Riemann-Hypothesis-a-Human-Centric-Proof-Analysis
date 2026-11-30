"""Partition every source file at every change of its containing declaration rows."""
import argparse
from collections import Counter, defaultdict
from contextlib import ExitStack
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import zipfile

from source_line_lookup import lookup, read_table

SOURCE_SHA = "aab513080c72260bf05a5bf89192d3c10bf62b9c45bfb08ab09d754f1cb82639"
SHORE_SHA = "bdfeae289f2db8b279816439049f26ba69ec993af2bab3b30d53340fe02493b9"
STATUS = ("gap", "single", "same_span", "different_spans")
MODULES_PER_PART = 25000
EXPECTED_LINES = 17374215
EXPECTED_MODULES = 175187
EXPECTED_DECLS = 1063284
ZIP_LIMIT = 20000000


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def writer_for(stack, archive, member, header):
    raw = stack.enter_context(archive.open(member, "w"))
    text = stack.enter_context(io.TextIOWrapper(raw, encoding="utf-8", newline=""))
    writer = csv.writer(text, delimiter="\t", lineterminator="\n")
    writer.writerow(header)
    return writer


def new_zip(path):
    return zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6)


def part_name(part):
    return f"source-line-part-{part:02}.zip"


def partition(length, records):
    """Input and output endpoints are both inclusive; removals occur at stop+1."""
    events = defaultdict(list)
    start_stop = {}
    for key, start, stop in records:
        events[start].append((True, key))
        events[stop + 1].append((False, key))
        start_stop[key] = start, stop
    events[1]
    events[length + 1]
    active = set()
    last = 1
    for point, changes in sorted(events.items()):
        if last < point:
            keys = sorted(active)
            if not keys:
                tag = "gap"
            elif len(keys) == 1:
                tag = "single"
            elif len({start_stop[k] for k in keys}) == 1:
                tag = "same_span"
            else:
                tag = "different_spans"
            yield last, point - 1, tag, keys
        for entering, key in changes:
            if entering:
                active.add(key)
            else:
                active.remove(key)
        last = point
    if active:
        raise ValueError("Unclosed source ranges")


def inventory(path):
    modules = {}
    by_path = {}
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            archive_path = row["archive_path"]
            if not archive_path.startswith("lean/src/") or not archive_path.endswith(".lean"):
                continue
            fid = int(row["file_id"])
            part = 1 + len(modules) // MODULES_PER_PART
            if fid in modules or archive_path in by_path:
                raise ValueError("Duplicate source catalog file")
            modules[fid] = (archive_path, int(row["physical_lines"]), part)
            by_path[archive_path] = fid
    if len(modules) != EXPECTED_MODULES or sum(v[1] for v in modules.values()) != EXPECTED_LINES:
        raise ValueError("Unexpected source release denominator")
    return modules, by_path


def write_parts(out, shore, modules, by_path):
    spans = defaultdict(list)
    counts, examples, stats = Counter(), {}, Counter()
    paths = {p: out / part_name(p) for _, _, p in modules.values()}
    all_names = set()
    with ExitStack() as owners:
        archives = {p: owners.enter_context(new_zip(path)) for p, path in paths.items()}
        with gzip.open(shore, "rt", encoding="utf-8", newline="") as src, ExitStack() as declarations:
            original = csv.DictReader(src)
            header = ("decl_csv_row", "file_id", *original.fieldnames)
            writers = {p: writer_for(declarations, a, "declarations.tsv", header) for p, a in archives.items()}
            for key, rec in enumerate(original, 1):
                fid = by_path["lean/" + rec["file"]]
                path, length, part = modules[fid]
                start, stop = int(rec["start_line"]), int(rec["end_line"])
                if not 1 <= start <= stop <= length or (stop-start+1) != int(rec["lines"]):
                    raise ValueError(f"Invalid command span on input record {key}")
                if rec["decl"] in all_names:
                    raise ValueError(f"Duplicate original declaration {rec['decl']!r}")
                all_names.add(rec["decl"])
                spans[fid].append((key, start, stop))
                writers[part].writerow((key, fid, *rec.values()))
                stats["declaration_rows"] += 1
                stats["generated"] += rec["generated"] == "true"
                stats["in_cone"] += rec["in_cone"] == "true"
                stats["command_span_differs_from_compiled"] += (
                    rec["start_line"] != rec["range_start_line"] or rec["end_line"] != rec["range_end_line"])
        if len(all_names) != EXPECTED_DECLS:
            raise ValueError("Unexpected source declaration count")
        del all_names
        counts["modules_with_no_declaration_rows"] = sum(fid not in spans for fid in modules)
        counts["lines_in_modules_with_no_declaration_rows"] = sum(length for fid, (_, length, _) in modules.items() if fid not in spans)
        counts["zero_line_modules"] = sum(length == 0 for _, length, _ in modules.values())
        with ExitStack() as partitions:
            writers = {p: writer_for(partitions, a, "intervals.tsv",
                       ("file_id", "first_line", "last_line", "status", "decl_csv_rows")) for p, a in archives.items()}
            for fid, (path, length, part) in modules.items():
                for lo, hi, tag, keys in partition(length, spans.get(fid, ())):
                    writers[part].writerow((fid, lo, hi, tag, ",".join(map(str, keys))))
                    counts[f"{tag}_lines"] += hi - lo + 1
                    counts[f"{tag}_intervals"] += 1
                    counts["max_rows_on_one_line"] = max(counts["max_rows_on_one_line"], len(keys))
                    if tag not in examples:
                        examples[tag] = (path, lo, hi, keys)
    counts.update(stats)
    return paths, counts, examples


def verify_parts(paths, modules):
    """Reopen published bytes. Check contiguous coverage and every ID's span in both directions."""
    checked = Counter()
    first_example = {}
    for part, path in sorted(paths.items()):
        files = {fid: length for fid, (_, length, p) in modules.items() if p == part}
        next_line = {fid: 1 for fid in files}
        with zipfile.ZipFile(path) as archive:
            if archive.testzip() is not None:
                raise ValueError("CRC failure")
            declarations = {}
            for row in read_table(archive, "declarations.tsv"):
                key, fid = int(row["decl_csv_row"]), int(row["file_id"])
                if key in declarations or "lean/" + row["file"] != modules[fid][0] or fid not in files:
                    raise ValueError("Dictionary cross-reference failure")
                declarations[key] = (fid, int(row["start_line"]), int(row["end_line"]))
            hits = Counter()
            for interval in read_table(archive, "intervals.tsv"):
                fid, lo, hi = (int(interval[k]) for k in ("file_id", "first_line", "last_line"))
                if next_line[fid] != lo or not lo <= hi <= files[fid]:
                    raise ValueError("Discontinuous or overlapping interval partition")
                next_line[fid] = hi+1
                keys = [int(i) for i in interval["decl_csv_rows"].split(",") if i]
                if keys != sorted(set(keys)):
                    raise ValueError("Non-unique declaration in interval")
                spans = set()
                for key in keys:
                    f, a, b = declarations[key]
                    if f != fid or lo < a or hi > b:
                        raise ValueError("Containing records must contain their entire interval")
                    spans.add((a, b))
                    hits[key] += hi-lo+1
                tag = STATUS[0 if not keys else 1 if len(keys)==1 else 2 if len(spans)==1 else 3]
                if tag != interval["status"]:
                    raise ValueError("Wrong ambiguity label")
                checked[f"{tag}_lines"] += hi-lo+1
                checked[f"{tag}_intervals"] += 1
            for fid, length in files.items():
                if next_line[fid] != length+1:
                    raise ValueError(f"Uncovered source lines in file {fid}")
            for key, (_, a, b) in declarations.items():
                if hits[key] != b-a+1:
                    raise ValueError(f"Missing or repeated declaration coverage, row {key}")
        if path.stat().st_size >= ZIP_LIMIT:
            raise ValueError(f"{path} too large for native attachment")
        checked["files"] += len(files)
        checked["decls"] += len(declarations)
        print(f"Verified {path.name} ({len(files):,} files, {len(declarations):,} rows)", flush=True)
    if checked["files"] != EXPECTED_MODULES or checked["decls"] != EXPECTED_DECLS:
        raise ValueError("Verification did not traverse entire release")
    return checked


README = """The eight numbered ZIPs each hold two ordinary UTF-8 TSVs. Every numbered ZIP is independently readable.
modules.tsv in the navigation ZIP maps original census file IDs and paths to lengths and numbered ZIPs.
intervals.tsv gives closed first_line and last_line, a status and all matching Shore decl_csv_rows.
declarations.tsv preserves every original Shore data column and adds decl_csv_row (1-based CSV DATA record,
excluding header) and file_id (the separate original source census identifier). Join on decl_csv_row.
Shore's unique original key is decl (the Lean name). These numeric row locators are local to this pinned
CSV and are unrelated to the identifiers in other dependency datasets. Cross datasets by name and location.

gap = no declaration row in the v0.2.1 table contains the line (which may still contain Lean code).
single = one declaration row. same_span = two or more declaration rows with identical start/end coordinates.
different_spans = two or more declaration rows whose start/end coordinates differ. The physical line is
listed only once and all candidate declarations are retained. Coordinates are 1-based and inclusive.
Mapping uses start_line/end_line, the source command, which may include e.g. attributes.
range_start_line/range_end_line are preserved as metadata and do not control the partition.
Mechanical containment does not identify a mathematical contribution, distinguish tokens on the same line,
or by itself decide if the proof depends on a line. in_cone is Shore's declaration-level use classification
for five published outputs. Gaps can include directives, duplicate source copies or commands missing a
represented constant. Each nonempty original file has contiguous coverage from 1 to its last physical line.

To query with Python 3: place source-line-navigation.zip and the required numbered ZIP(s) in one folder.
Copy source_line_lookup.py out of the navigation ZIP into that folder, leave all ZIPs intact, and run:
python source_line_lookup.py Main 5
python source_line_lookup.py src/Main.lean 5
The output contains all original input columns for every containing declaration. To locate the required part
first, open modules.tsv from the navigation ZIP and search its archive_path column (e.g. lean/src/Main.lean).
The script can be used from another directory with --folder. It does not require network or third-party packages.

Rebuild with Python 3.11+ and the two digest-checked inputs:
python source_line_index.py --shore decls.csv.gz --census files.tsv --out ./line-index
Place both Python scripts side by side. Verification reopens every compressed data part, checks its CRC, checks
the exact gap-free ordered line partition per original file, then checks containment for every declaration
matched to every output interval and compares its total classified length to the original command length.
Original pins and per-part digests are given in summary.json. Its hashes apply to this published build.
"""


def build(shore, census, out):
    if digest(census) != SOURCE_SHA or digest(shore) != SHORE_SHA:
        raise ValueError("Source checksum mismatch")
    modules, by_path = inventory(census)
    out.mkdir(parents=True, exist_ok=True)
    paths, counts, examples = write_parts(out, shore, modules, by_path)
    verified = verify_parts(paths, modules)
    for tag in STATUS:
        for measure in ("lines", "intervals"):
            label = f"{tag}_{measure}"
            if verified[label] != counts[label]:
                raise ValueError("Partition and independent readback disagree")
    if sum(verified[f"{s}_lines"] for s in STATUS) != EXPECTED_LINES:
        raise ValueError("Verified source lines do not match audited release total")
    report = {"source_commit":"40e56bab026552e089d7afcfeff08d2defb9c005",
              "source_archive_sha256":"9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc",
              "source_census_sha256":SOURCE_SHA, "shore_decls_sha256":SHORE_SHA,
              "source":"https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005",
              "shore":"https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1",
              "schema":"https://github.com/james-shore/rh-proof-dependencies/blob/v0.2.1/docs/dataset.md",
              "files":len(modules), "physical_lines":EXPECTED_LINES,
              "counts":dict(counts), "verified":dict(verified), "examples":examples,
              "parts":[{"file":p.name,"bytes":p.stat().st_size,"sha256":digest(p)} for p in paths.values()]}
    text = json.dumps(report, indent=2, ensure_ascii=False)
    (out/"summary.json").write_text(text, encoding="utf-8")
    navigation = out/"source-line-navigation.zip"
    with new_zip(navigation) as archive:
        archive.writestr("README.txt", README)
        archive.writestr("summary.json", text)
        archive.write(__file__, "source_line_index.py")
        archive.write(Path(__file__).with_name("source_line_lookup.py"), "source_line_lookup.py")
        with ExitStack() as tables:
            w = writer_for(tables, archive, "modules.tsv", ("file_id","archive_path","physical_lines","part"))
            for fid, (path, length, part) in modules.items():
                w.writerow((fid, path, length, part_name(part)))
    with zipfile.ZipFile(navigation) as archive:
        count = 0
        for item in read_table(archive, "modules.tsv"):
            path, length, part = modules[int(item["file_id"])]
            if (path,length,part_name(part)) != (item["archive_path"],int(item["physical_lines"]),item["part"]):
                raise ValueError("Navigation index differs from pinned source inventory")
            count += 1
        if count != EXPECTED_MODULES or archive.testzip() or navigation.stat().st_size >= ZIP_LIMIT:
            raise ValueError("Navigation index validation failure")
    for path, lo, hi, keys in examples.values():
        result = lookup(out, path, lo)
        if [int(x["decl_csv_row"]) for x in result["decls"]] != keys:
            raise ValueError("Public lookup did not recover the verified example")
    print(json.dumps({"navigation_bytes":navigation.stat().st_size, "navigation_sha256":digest(navigation),
                      "counts":counts, "verified":verified}, ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shore",type=Path,default=Path("analysis/data/shore-v0.2.1/decls.csv.gz"))
    parser.add_argument("--census",type=Path,default=Path("analysis/source_audit/files.tsv"))
    parser.add_argument("--out",type=Path,default=Path("analysis/source_line_output"))
    args=parser.parse_args()
    build(args.shore,args.census,args.out)

