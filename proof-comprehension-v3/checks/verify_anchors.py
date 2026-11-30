"""Resolve the manuscript's pinned Lean links directly against the authenticated release.

Run from the workspace: python proof-comprehension-v2/checks/verify_anchors.py
In an extracted bundle: python checks/verify_anchors.py --parts PATH_TO_THE_14_ORIGINAL_PARTS
Python 3.11+ is required. The script prefers the workspace archive helper and
falls back to the identical copy bundled under checks. Set --prior-inventory to
an existing analysis/source_audit directory for the optional historical check.
"""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from contextlib import ExitStack
from pathlib import Path
from urllib.parse import unquote, urlsplit

CHECKS = Path(__file__).resolve().parent
ROOT = CHECKS.parents[1]
workspace_helper = ROOT / "analysis" / "audit_source.py"
HELPER = workspace_helper if workspace_helper.is_file() else CHECKS / "audit_source.py"
sys.path.insert(0, str(HELPER.parent))
from audit_source import (ARCHIVE_HASH, MANIFEST_BLOB, MANIFEST_SOURCE, PARTS_SOURCE,
                          authenticated_parts, regular_members)

PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
REPOSITORY = "leanprover-community/riemann-hypothesis"
LINK = re.compile(r"https?://github\.com/[^\s()<>|]+")
FRAGMENT = re.compile(r"L([1-9]\d*)(?:-L([1-9]\d*))?")
PREFIX = f"/{REPOSITORY}/blob/{PIN}/src/"
# Blob IDs returned by GitHub's contents endpoint at PIN for a cross-section of the manuscript.
MIRROR_SAMPLE = {
    "Main.lean":
        "dbd5db70bc11b35f18fa5751216ab335321e7bfc",
    "Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean":
        "3ba7a590e84c5993882ea6c5dcf9fdbed5f07d4d",
    "Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypOfRpow.lean":
        "dde1c159371538875c28374574ca7e452b0450d9",
    "Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean":
        "f769999ac5e49241993e5efbf81e4d2cded18acd",
    "Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean":
        "4670fec488d1eb59a3cc52dffc8d0eab16e16b0b",
    "Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean":
        "0ab757164d73378933cd4c261b4bf0f670f2461e",
    "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShape.lean":
        "3f791ca182db235c4a8ff582d3f038019320d5cd",
    "Development/AbelianVarietyTheory/Statements/EllipticCurveLevels/ClosedAtLConclusionOfMem.lean":
        "965f8edd497289186739a8086a6f656e0c512dea",
    "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/EvaluationGridOfJoin.lean":
        "29e98a7965e2c497a7ff421f7160ae042eb2cae1",
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read_documents(directory):
    origins = defaultdict(lambda: defaultdict(Counter))
    documents = {}
    errors = []
    for document in sorted(directory.rglob("*.md")):
        label = document.relative_to(directory).as_posix()
        raw = document.read_bytes()
        links = 0
        for number, text in enumerate(raw.decode("utf-8").splitlines(), 1):
            for match in LINK.finditer(text):
                url = match.group().rstrip(".,")
                resolved = urlsplit(url)
                if not resolved.path.endswith(".lean"):
                    continue
                links += 1
                origin = f"{label}:{number}"
                if not resolved.path.startswith(PREFIX):
                    errors.append({"origin": origin, "url": url, "reason": "unrecognized Lean repository or pin"})
                    continue
                span = FRAGMENT.fullmatch(resolved.fragment)
                if not span:
                    errors.append({"origin": origin, "url": url, "reason": "missing or invalid line fragment"})
                    continue
                first = int(span[1])
                last = int(span[2] or first)
                if last < first:
                    errors.append({"origin": origin, "url": url, "reason": "reversed line range"})
                    continue
                path = unquote(resolved.path.removeprefix(PREFIX))
                for line in range(first, last + 1):
                    origins[path][line][origin] += 1
        documents[label] = {"sha256": sha256(raw), "lean_link_occurrences": links}
    if not origins:
        raise ValueError(f"No pinned Lean source anchors found in {directory}")
    return origins, documents, errors


def load_prior_inventory(folder, target_names):
    if not (folder / "summary.json").exists():
        return {}, None
    summary = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
    inventory = folder / "files.tsv"
    with inventory.open("rb") as source:
        digest = hashlib.file_digest(source, "sha256").hexdigest()
    if digest != summary["tsv_sha256"]["files.tsv"] or summary["archive_sha256"] != ARCHIVE_HASH:
        raise ValueError("The historical file inventory or its archive hash differs from its receipt")
    records = {}
    with inventory.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source, delimiter="\t"):
            path = row["archive_path"].removeprefix("lean/src/")
            if path in target_names:
                records[path] = row["sha256"]
    return records, digest


def write_tsv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as target:
        tsv = csv.writer(target, delimiter="\t", lineterminator="\n")
        tsv.writerow(("file", "line", "file_sha256", "line_sha256_without_lf",
                      "origin_count", "origins_document_and_line", "verbatim_source_line"))
        tsv.writerows(sorted(rows))


def verify(manuscript_dir, archive_dir, inventory_dir, output):
    origins, documents, failures = read_documents(manuscript_dir)
    previous, inventory_digest = load_prior_inventory(inventory_dir, origins)
    rows = []
    found = set()
    manifest = {}
    navigation = []
    mirror_blobs = {}
    prior_matches = 0
    with ExitStack() as stack:
        handles, parts = authenticated_parts(archive_dir, stack)
        for name, data in regular_members(handles):
            if name in manifest:
                raise ValueError(f"Duplicate archive member: {name}")
            digest = sha256(data)
            manifest[name] = digest
            if not name.startswith("lean/src/"):
                continue
            path = name.removeprefix("lean/src/")
            if path in MIRROR_SAMPLE:
                mirror_blobs[path] = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
            if path not in origins:
                continue
            found.add(path)
            if inventory_digest:
                if previous.get(path) == digest:
                    prior_matches += 1
                else:
                    failures.append({"path": path, "reason": "prior file inventory SHA-256 differs or is missing"})
            lines = data.split(b"\n")
            if not lines[-1]:
                lines.pop()
            for number, references in origins[path].items():
                if number > len(lines):
                    failures.append({"path": path, "line": number, "reason": f"only {len(lines)} physical lines"})
                    continue
                raw = lines[number - 1]
                text = raw.decode("utf-8")
                counts = " | ".join(f"{source} ({n})" if n > 1 else source
                                    for source, n in sorted(references.items()))
                rows.append((path, number, digest, sha256(raw), sum(references.values()), counts, text))
                stripped = text.strip()
                if not stripped or stripped.startswith(("import ", "public import ", "private import ")):
                    navigation.append({"path": path, "line": number, "kind": "import" if stripped else "blank"})
    failures.extend({"path": path, "reason": "file missing from authenticated archive"}
                    for path in sorted(set(origins) - found))
    # The release publishes a Git blob containing one SHA-256 row for every regular file.
    manifest_text = "".join(f"{digest}  {name}\n" for name, digest in sorted(manifest.items())).encode()
    git_blob = hashlib.sha1(f"blob {len(manifest_text)}\0".encode() + manifest_text).hexdigest()
    if git_blob != MANIFEST_BLOB:
        failures.append({"reason": "recreated per-file manifest differs from the published Git blob"})
    for path, expected in MIRROR_SAMPLE.items():
        if mirror_blobs.get(path) != expected:
            failures.append({"path": path, "reason": "archive bytes differ from the pinned GitHub sample"})

    output.mkdir(exist_ok=True, parents=True)
    table = output / "source-anchors.tsv"
    write_tsv(table, rows)
    receipt = {
        "pin": PIN, "repository": REPOSITORY, "scope": "all GitHub Lean links in all Markdown files under the manuscript directory",
        "archive_helper_sha256": sha256(HELPER.read_bytes()), "verifier_sha256": sha256(Path(__file__).read_bytes()),
        "documents": documents, "document_count": len(documents),
        "chapter_count": sum(label.startswith("chapters/") for label in documents),
        "lean_url_occurrences": sum(item["lean_link_occurrences"] for item in documents.values()),
        "unique_requested_files": len(origins), "matched_unique_files": len(found),
        "unique_requested_path_line_pairs": sum(len(items) for items in origins.values()),
        "verified_path_line_pairs": len(rows),
        "archive_parts": parts, "archive_bytes": sum(part["bytes"] for part in parts),
        "archive_sha256": ARCHIVE_HASH, "published_parts_source": PARTS_SOURCE,
        "regular_archive_members_hashed": len(manifest), "recreated_manifest_git_blob": git_blob,
        "published_manifest_git_blob": MANIFEST_BLOB, "published_manifest_source": MANIFEST_SOURCE,
        "historical_files_tsv_sha256": inventory_digest,
        "cited_files_matching_historical_sha256": prior_matches,
        "mirror_sample_expected_git_blobs": MIRROR_SAMPLE, "mirror_sample_archive_git_blobs": mirror_blobs,
        "pinned_mirror_sample_matches": sum(mirror_blobs.get(path) == value
                                             for path, value in MIRROR_SAMPLE.items()),
        "anchors_tsv_sha256": sha256(table.read_bytes()),
        "blank_or_import_line_anchors": sorted(navigation, key=lambda n: (n["path"], n["line"])),
        "failure_count": len(failures), "failures": failures,
        "interpretation": "Checks archive identity, file bytes and cited physical lines. Mathematical interpretation and kernel replay are separate checks."
    }
    (output / "source-anchors.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n",
                                                encoding="utf-8", newline="\n")
    print(f"{len(documents)} documents including {receipt['chapter_count']} chapters; {receipt['lean_url_occurrences']} link occurrences; "
          f"{len(found)} files; {len(rows)} distinct line anchors; "
          f"{len(navigation)} blank/import destinations; {len(failures)} failures")
    return bool(failures)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manuscript", type=Path, default=CHECKS.parent)
    parser.add_argument("--parts", type=Path, default=ROOT / "analysis" / "data")
    parser.add_argument("--prior-inventory", type=Path, default=ROOT / "analysis" / "source_audit")
    parser.add_argument("--output", type=Path, default=CHECKS)
    args = parser.parse_args()
    sys.exit(verify(args.manuscript, args.parts, args.prior_inventory, args.output))
