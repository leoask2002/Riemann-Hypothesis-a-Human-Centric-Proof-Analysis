"""Build a portable ZIP and verify its machine-readable audit without Lean."""
import argparse
import csv
import gzip
import hashlib
import io
import json
from array import array
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
AR = HERE / "rh-backwards-audit.zip"
REQUIRED = (
    "scope.md", "results.md", "pilot-original.md", "sernau.md", "complex-twist.md", "junction-review.md",
    "blinded-source-reading.md",
    "replay-guide.md", "audit_graph.py", "build_operations.py", "build_junctions.py", "package_audit.py",
    "graph-receipt.json", "operations-receipt.json",
    "declarations-1.csv.gz", "declarations-2.csv.gz", "operations.csv", "junctions.csv",
    "explicit-pairs.csv", "pilot-operations.csv", "pilot-anchors.csv", "compact-operations.csv",
    "exact-alias-memberships.csv", "wrapper-memberships.csv", "forwarding-exceptions.csv",
    "pilot-replay.py", "pilot-receipt.json", "sernau_check.py", "sernau-receipt.json",
)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def build():
    extras = (sorted(HERE.glob("replay_*.py")) + sorted(HERE.glob("*-verification.json"))
              + sorted(HERE.glob("historical-dates-*.csv")))
    members = {n: (HERE / n).read_bytes() for n in REQUIRED}
    members.update({f.name: f.read_bytes() for f in extras})
    originals = {
        "frozen/rh-methods.csv": HERE.parent / "reconstruction-v2/rh-methods.csv",
        "frozen/ledger-3-4a.csv": HERE.parent / "reconstruction-v3-4-followup/ledger-3-4a.csv",
        "frozen/replay-3-4a.json": HERE.parent / "reconstruction-v3-4-followup/verified.json",
    }
    members.update({n: p.read_bytes() for n, p in originals.items()})
    manifest = {n: {"size": len(b), "sha256": sha(b)} for n, b in members.items()}
    members["manifest.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    with ZipFile(AR, "w") as z:
        for name, data in sorted(members.items()):
            item = ZipInfo(name, date_time=(2026, 11, 30, 0, 0, 0))
            item.compress_type = ZIP_STORED if name.endswith(".gz") else ZIP_DEFLATED
            z.writestr(item, data)
    return AR


def records(z, name):
    with z.open(name) as raw, io.TextIOWrapper(raw, encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


def verify(path):
    with ZipFile(path) as z:
        manifest = json.loads(z.read("manifest.json"))
        assert len(z.namelist()) == len(manifest) + 1
        assert set(z.namelist()) == set(manifest) | {"manifest.json"}
        assert set(REQUIRED) <= set(manifest)
        for n, entry in manifest.items():
            assert len(data := z.read(n)) == entry["size"] and sha(data) == entry["sha256"], n
        receipt = json.loads(z.read("graph-receipt.json"))
        for name, digest in receipt["outputs"].items():
            assert manifest[name]["sha256"] == digest
        frozen = list(records(z, "frozen/rh-methods.csv"))
        assert len(frozen) == 58 and len({(r["prerequisite_id"], r["consumer_id"]) for r in frozen}) == 56
        operations = {r["id"]: r for r in records(z, "operations.csv")}
        junctions = {r["id"]: r for r in records(z, "junctions.csv")}
        assert len(junctions) == 34 and {r["method_id"] for r in frozen} <= operations.keys()
        accepted = {int(r["consumer"]) for r in records(z, "exact-alias-memberships.csv")}
        wrappers = {int(r["consumer"]) for r in records(z, "wrapper-memberships.csv")}
        assert len(accepted) == receipt["exact_alias_memberships_in_cone"] and len(wrappers) == 5
        size = receipt["release_nodes"]
        moves = array("i", [-2]) * size
        distance = array("i", [-2]) * size
        masks = bytearray(size)
        count = linked = body = cut = 0
        for n in (1, 2):
            with z.open(f"declarations-{n}.csv.gz") as raw, gzip.open(raw, "rt", encoding="utf-8") as f:
                for row in csv.DictReader(f):
                    node, nxt = int(row["declaration_id"]), int(row["nearest_next_consumer"])
                    mask = int(row["export_mask"])
                    assert 0 <= node < size and not masks[node] and 0 < mask <= 31
                    key_set = set(filter(None, row["operation_occurrences"].split("|")))
                    assert key_set <= operations.keys() | junctions.keys() | {"B00"}, key_set
                    moves[node], masks[node], distance[node] = nxt, mask, int(row["min_distance"])
                    count += 1
                    linked += bool(key_set)
                    body += int(row["via_body_only"])
                    cut += int(row["survives_56_pair_cut"])
        assert (count, body, cut) == (807003, 801901, 464354)
        assert count - linked == receipt["declarations_unassigned_to_operations"]
        assert masks.count(31) == 806978
        for node, next_node in enumerate(moves):
            if masks[node]:
                if next_node == -1:
                    assert distance[node] == 0 and node in wrappers
                else:
                    assert masks[node] & masks[next_node] == masks[next_node] and distance[node] == distance[next_node] + 1
        return {"archive_sha256": sha(path.read_bytes()), "bytes": path.stat().st_size,
                "checked_members": len(manifest), "declaration_rows": count, "operation_rows": len(operations),
                "junction_rows": len(junctions), "body_only": body, "after_cut": cut,
                "aliased": len(accepted), "wrapper_rows": len(wrappers)}


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--verify", type=Path)
    args = cli.parse_args()
    print(json.dumps(verify(args.verify or build()), indent=2))
