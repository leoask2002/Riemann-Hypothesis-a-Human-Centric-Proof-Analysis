"""Run the offline publication checks with Python 3.11+."""
import csv
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    subprocess.run([sys.executable, "-B", *args], cwd=ROOT, check=True)


class AtlasLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.anchors = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if "id" in fields:
            if fields["id"] in self.anchors:
                raise ValueError("Duplicate atlas anchor " + fields["id"])
            self.anchors.add(fields["id"])
        if fields.get("href", "").startswith("#"):
            self.links.append(fields["href"][1:])


def main():
    if not __debug__:
        raise RuntimeError("Use standard Python; the research replay includes assertions.")
    manifest = json.loads((ROOT / "data/review-snapshot.json").read_text(encoding="utf-8"))
    for name, expected in manifest["public_input_sha256"].items():
        with (ROOT / name).open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
                raise ValueError(f"Published input hash differs: {name}")
    run("scripts/export_atlas.py", "--check")
    run("scripts/review.py")
    for script in ("replay.py", "check-coding.py", "check-partitions.py"):
        run(f"manuscript/v1/anc/{script}")
    parser = AtlasLinks()
    parser.feed((ROOT / "figures/atlas.html").read_text(encoding="utf-8"))
    if set(parser.links) - parser.anchors or (len(parser.anchors), len(parser.links)) != (112, 213):
        raise ValueError("Atlas record/edge census or anchor mismatch")
    with (ROOT / "data/operations.csv").open(encoding="utf-8", newline="") as s:
        ops = list(csv.DictReader(s))
    frozen = [op for op in ops if op["original_58_whole_use_bin"]]
    from collections import Counter
    if Counter(r["original_58_whole_use_bin"] for r in frozen) != {"2+":34, "1":14, "0":10}:
        raise ValueError("Frozen historical verdict census changed")
    run("backwards-audit/package_audit.py", "--verify", "backwards-audit/rh-backwards-audit.zip")
    with ZipFile(ROOT / "analysis/clustering/cluster-reproduction-kit.zip") as archive:
        manifest = json.loads(archive.read("SHA256.json"))
        if set(archive.namelist()) != set(manifest) | {"SHA256.json"}:
            raise ValueError("Unexpected clustering archive member")
        for name, receipt in manifest.items():
            with archive.open(name) as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != receipt["sha256"]:
                    raise ValueError("Cluster input mismatch: " + name)
    run("scripts/check_endpoints.py", "--log", "verification/upstream-audit.log")
    run("manuscript/v2/verify.py", "--repo", ".")
    run("manuscript/trace/verify.py")
    print("Offline checks passed, including 112 atlas anchors and 213 internal links.")


if __name__ == "__main__":
    main()
