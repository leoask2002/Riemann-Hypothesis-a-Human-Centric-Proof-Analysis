"""Reproduce the source-path classification census without downloading proof code.

Run with an optional local files.sha256 path, or stream only the pinned public
manifest. Output is JSON on stdout. File counts and examples describe the
release tree; they are not theorem counts or target-reachable dependency counts.
"""

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
import sys
from urllib.request import urlopen

from fields import ENGINEERING, UNKNOWN, classify_detail


COMMIT = "af705e0d9a5904326eb0693310e36d9484df7f8f"
URL = f"https://raw.githubusercontent.com/tamnd/riemann-lean/{COMMIT}/manifests/files.sha256"
MANIFEST_BYTES = 29917078
MANIFEST_GIT_BLOB = "04ad69b8e29fc19c3ceac6a2abd292df9f49f3c7"


def census(lines):
    blob = hashlib.sha1(f"blob {MANIFEST_BYTES}\0".encode())
    sha = hashlib.sha256()
    file_count = 0
    classified = 0
    field_mass = Counter()
    rule_counts = Counter()
    evidence_counts = Counter()
    assignment_depth = Counter()
    unmatched_roots = Counter()
    seen = set()
    byte_count = 0
    for line in lines:
        byte_count += len(line)
        blob.update(line)
        sha.update(line)
        checksum, path = line.decode("utf-8").rstrip("\r\n").split("  ", 1)
        if not (len(checksum) == 64 and path.startswith("lean/src/") and path.endswith(".lean")):
            continue
        if path in seen:
            raise ValueError(f"Repeated release source path: {path}")
        seen.add(path)
        result = classify_detail(path)
        file_count += 1
        rule_counts[result.rule] += 1
        if result.rule == "subject-component":
            evidence_counts[result.evidence] += 1
            assignment_depth["leaf" if result.module == result.evidence else "ancestor"] += 1
        if result.rule == "unmatched":
            unmatched_roots[result.module.split(".", 1)[0]] += 1
        if result.fields not in ((UNKNOWN,), (ENGINEERING,)):
            classified += 1
        for field in result.fields:
            field_mass[field] += Fraction(1, len(result.fields))
    if byte_count != MANIFEST_BYTES or blob.hexdigest() != MANIFEST_GIT_BLOB:
        raise ValueError("Manifest does not match the pinned Git blob")
    if sum(field_mass.values()) != file_count:
        raise AssertionError("Field mass does not reconcile to source file count")
    return {
        "corpus": "Every distinct lean/src/**/*.lean path including direct children",
        "unit": "one source file",
        "manifest_url": URL,
        "manifest_git_blob": blob.hexdigest(),
        "manifest_sha256": sha.hexdigest(),
        "manifest_bytes": byte_count,
        "source_files": file_count,
        "mathematically_classified_files": classified,
        "rule_counts": dict(sorted(rule_counts.items())),
        "subject_component_location": dict(assignment_depth),
        "most_used_source_components": dict(evidence_counts.most_common(15)),
        "unmatched_by_source_root": dict(unmatched_roots.most_common()),
        "field_mass": {key: float(n) for key, n in field_mass.most_common()},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("manifest", nargs="?", help="optional path to the pinned files.sha256")
    args = parser.parse_args()
    stream = open(args.manifest, "rb") if args.manifest else urlopen(URL, timeout=120)
    with stream:
        json.dump(census(stream), sys.stdout, indent=2, ensure_ascii=False)
    print()
