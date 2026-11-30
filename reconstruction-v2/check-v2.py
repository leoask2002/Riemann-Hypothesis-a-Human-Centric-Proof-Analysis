"""Replay the RH reconstruction v2 ledgers with Python 3.8+ (standard library)."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
import lzma
from pathlib import Path
import re
import sqlite3
from zipfile import BadZipFile, ZipFile

PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
SOURCE = re.compile(r"https://github\.com/leanprover-community/riemann-hypothesis/blob/([a-f0-9]{40})/src/([^?#\s]+\.lean)#L([1-9][0-9]*)")
STATUSES = ("derived", "open", "scope")
BINS = {
    "2+": "G02 G04 G05 G07 G08 G09 G11 G15 G16 G18 G19 G20 G23 G24 G26 G27 G29 G33 G35 G50 G51 A02 A03 A04 A05 A08 A09 A12 A14 A15 A16 A18 A19 A20",
    "1": "G03 G06 G13 G25 G30 G32 G34 G49 A01 A06 A10 A11 A13 A17",
    "0": "G01 G10 G12 G14 G17 G21 G22 G31 A07 A21",
}
FROZEN = {name: label for label, names in BINS.items() for name in names.split()}
NEW = set("R01 R02 R03 R04 R05".split())
OLD_JOINS = {f"J{i:02}" for i in range(1, 28)}
NEW_JOINS = set("J-Aζ J-log J-native J-local J-Eis J-toric J-frame".split())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_csv(path, fields, key):
    output = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        headers = reader.fieldnames or []
        require(set(fields.split()) <= set(headers) and len(set(headers)) == len(headers),
                f"{path.name}: missing or duplicate column")
        for number, row in enumerate(reader, 2):
            require(None not in row and None not in row.values(), f"{path.name}:{number}: row width")
            identity = row[key].strip()
            require(identity and identity == row[key] and identity not in output,
                    f"{path.name}:{number}: empty, padded or duplicate ID {identity!r}")
            output[identity] = row
    return output


def roster(records, expected, label):
    missing = sorted(expected - records.keys())
    extra = sorted(records.keys() - expected)
    require(not missing and not extra, f"{label}: missing={missing}, unexpected={extra}")


def decision_counts(records, ids):
    counts = Counter(records[i]["decision"] for i in ids)
    return {s: counts[s] for s in STATUSES}


def validate(ops, joins):
    roster(ops, FROZEN.keys() | NEW, "operation roster")
    roster(joins, OLD_JOINS | NEW_JOINS, "junction roster")
    for records in (ops, joins):
        for key, row in records.items():
            require(row["decision"] in STATUSES and row["summary"].strip(),
                    f"{key}: invalid decision or empty summary")
    anchors = defaultdict(set)
    for key, row in ops.items():
        if key in FROZEN:
            require(row["frozen_bin"] == FROZEN[key], f"{key}: wrong frozen bin")
        else:
            require(row["frozen_bin"] == "", f"{key}: addition counted in frozen bins")
        for field in ("producer_id", "consumer_id"):
            require(re.fullmatch(r"[1-9][0-9]*", row[field]), f"{key}: invalid {field}")
        require(row["producer_id"] != row["consumer_id"], f"{key}: identical edge endpoints")
        match = SOURCE.fullmatch(row["source"])
        require(match is not None and match[1] == PIN, f"{key}: invalid source URL, line or revision")
        anchors["lean/src/" + match[2]].add(int(match[3]))
    return anchors


def check_crosswalk(ops, path):
    fields = "method_id qualifying_uses_bin prerequisite_id consumer_id edge_mask"
    crosswalk = read_csv(path, fields, "method_id")
    roster(crosswalk, set(FROZEN), "historical crosswalk")
    for key, old in crosswalk.items():
        row = ops[key]
        require(row["frozen_bin"] == old["qualifying_uses_bin"]
                and row["producer_id"] == old["prerequisite_id"]
                and row["consumer_id"] == old["consumer_id"], f"{key}: frozen row mismatch")
    return crosswalk


def check_graph(ops, db, crosswalk):
    masks = Counter()
    for key, row in ops.items():
        edge = db.execute("""
            SELECT e.kind_mask, p.target_mask, c.target_mask, p.target_distance, c.target_distance, n.file, n.line
            FROM edges e JOIN scores p ON p.id=e.prerequisite JOIN scores c ON c.id=e.consumer
            JOIN nodes n ON n.id=e.prerequisite
            WHERE e.prerequisite=? AND e.consumer=?
        """, (int(row["producer_id"]), int(row["consumer_id"]))).fetchone()
        require(edge is not None and edge[1] & edge[2] and edge[0] in (1, 2, 3),
                f"{key}: missing directed on-route edge")
        link = SOURCE.fullmatch(row["source"])
        require(link[2] == edge[5] and int(link[3]) >= edge[6], f"{key}: producer file/line mismatch")
        if key in FROZEN:
            require(edge[0] & 2 and edge[4] < edge[3], f"{key}: historical body/distance mismatch")
        if crosswalk and key in crosswalk:
            require(int(crosswalk[key]["edge_mask"]) == edge[0], f"{key}: historical edge-mask mismatch")
        masks[edge[0]] += 1
    return dict(sorted(masks.items()))


def check_archive(path, anchors):
    with ZipFile(path) as bundle:
        receipt = json.loads(bundle.read("project/receipt.json"))
        require(receipt["project"] == PIN, "archive source revision differs")
        blocks = defaultdict(list)
        with io.TextIOWrapper(bundle.open("project/files.tsv"), encoding="utf-8", newline="") as src:
            for row in csv.DictReader(src, delimiter="\t"):
                if row["path"] in anchors:
                    blocks[int(row["block"])].append(row)
        seen = set()
        for block, rows in blocks.items():
            data = lzma.decompress(bundle.read(f"project/blocks/{block:03d}.xz"))
            for row in rows:
                file = row["path"]
                offset, size = int(row["offset"]), int(row["bytes"])
                contents = data[offset:offset + size]
                require(hashlib.sha256(contents).hexdigest() == row["sha256"], f"{file}: source hash")
                require(max(anchors[file]) <= len(contents.decode().splitlines()), f"{file}: line beyond EOF")
                seen.add(file)
        require(seen == set(anchors), "archive missing cited project file")
    return len(seen)


def expect_failure(label, function, *args):
    try:
        function(*args)
    except ValueError as error:
        return str(error)
    raise ValueError(f"negative control unexpectedly passed: {label}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operations", type=Path)
    parser.add_argument("junctions", type=Path)
    parser.add_argument("--crosswalk", type=Path, help="frozen rh-methods.csv")
    parser.add_argument("--database", type=Path, help="compiled rankings.sqlite")
    parser.add_argument("--archive", type=Path, help="formal-proof-sources.zip")
    parser.add_argument("--negative-controls", action="store_true", help="reject in-memory altered records")
    args = parser.parse_args()
    ops = read_csv(args.operations, "id decision frozen_bin producer_id consumer_id source summary", "id")
    joins = read_csv(args.junctions, "id decision summary", "id")
    anchors = validate(ops, joins)
    result = {
        "source_pin_in_operation_urls": PIN,
        "frozen_bins": dict(Counter(ops[i]["frozen_bin"] for i in sorted(FROZEN))),
        "operation_decisions": {k: decision_counts(ops, ids) for k, ids in (
            ("frozen_58", FROZEN), ("added_5", NEW), ("total_63", ops))},
        "junction_decisions": {k: decision_counts(joins, ids) for k, ids in (
            ("frozen_27", OLD_JOINS), ("added_7", NEW_JOINS), ("total_34", joins))},
    }
    crosswalk = check_crosswalk(ops, args.crosswalk) if args.crosswalk else {}
    if crosswalk:
        result["historical_rows_matched"] = len(crosswalk)
    if args.archive:
        result["archive_source_files_hash_and_line_checked"] = check_archive(args.archive, anchors)
    controls = {}
    if args.negative_controls:
        invalid = dict(ops)
        invalid["R99"] = invalid.pop("R01")
        controls["changed_id"] = expect_failure("changed ID", validate, invalid, joins)
        altered = dict(ops, A01=dict(ops["A01"], consumer_id=ops["A01"]["producer_id"]))
        if crosswalk:
            controls["changed_historical_pair"] = expect_failure("changed pair", check_crosswalk, altered, args.crosswalk)
    if args.database:
        with sqlite3.connect(args.database.resolve().as_uri() + "?mode=ro", uri=True) as db:
            result["compiled_edges_by_mask"] = check_graph(ops, db, crosswalk)
            if args.negative_controls:
                controls["changed_compiled_pair"] = expect_failure("changed compiled pair", check_graph, altered, db, {})
    if controls:
        result["negative_controls_rejected"] = controls
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, csv.Error, OSError, KeyError, sqlite3.Error, BadZipFile) as exc:
        raise SystemExit(f"FAIL: {exc}") from None
