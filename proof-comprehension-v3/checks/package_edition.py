"""Verify the rendered publication and assemble a deterministic portable bundle."""
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
CHECKS = ROOT / "checks"
BASENAME = "proof-comprehension-iteration-3"


def read(name):
    return json.loads((CHECKS / name).read_text(encoding="utf-8"))


def digest(data):
    return sha256(data).hexdigest()


def main():
    qa = read("reader-qa.json")
    sources = read("source-anchors.json")
    graph = read("cone-receipt.json")
    paths = read("junction-paths.json")
    locations = read("catalog-check.json")
    book = WORKSPACE / f"{BASENAME}.html"
    assert qa["offline"] and not qa["pendingPages"]
    assert set(qa["includedPages"]) == set(read("pages.json"))
    assert digest(book.read_bytes()) == qa["htmlSHA256"]
    for rel, published_hash in qa["sourceSHA256"].items():
        assert digest((ROOT / rel).read_bytes()) == published_hash, rel
    assert sources["failure_count"] == 0 and not sources["blank_or_import_line_anchors"]
    assert all(digest((ROOT / p).read_bytes()) == d["sha256"] for p,d in sources["documents"].items())
    assert sources["verified_path_line_pairs"] == sources["unique_requested_path_line_pairs"]
    assert graph["node_masks_compared"] == graph["release_nodes"] and graph["mask_discrepancies"] == 0
    assert graph["nearest_distance_discrepancies"] == 0
    assert graph["inclusive_union_nodes"] == locations["verified_catalog_rows"]
    assert digest((CHECKS / "scoped-declarations.tsv.gz").read_bytes()) == graph["catalog_sha256"]
    assert paths["pairs_tested"] == 26 and paths["pairs_reachable"] == 24
    for name,count in [("obligations",27),("study-crosswalk",102),("method-crosswalk",31)]:
        with (CHECKS/(name+".tsv")).open(encoding="utf-8", newline="") as f:
            assert sum(1 for _ in csv.DictReader(f,delimiter="\t")) == count
    members = {book.name:book.read_bytes()}
    prior = WORKSPACE / "proof-comprehension-iteration-2.zip"
    with ZipFile(prior) as previous:
        assert previous.testzip() is None
    members[prior.name] = prior.read_bytes()
    for path in sorted(ROOT.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix not in {".pyc",".tmp"}:
            members[path.relative_to(WORKSPACE).as_posix()] = path.read_bytes()
    members["SHA256SUMS.txt"] = "".join(f"{digest(data)}  {name}\n" for name,data in sorted(members.items())).encode()
    archive = WORKSPACE / f"{BASENAME}.zip"
    with ZipFile(archive,"w") as target:
        for name,data in sorted(members.items()):
            entry = ZipInfo(name,date_time=(2026,11,24,0,0,0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            target.writestr(entry,data,compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(archive) as target:
        assert target.testzip() is None
        assert all(target.read(name)==data for name,data in members.items())
    print(json.dumps({"name":archive.name,"bytes":archive.stat().st_size,"members":len(members),
                      "sha256":digest(archive.read_bytes()),"html":qa["htmlSHA256"]},indent=2))


if __name__ == "__main__":
    main()
