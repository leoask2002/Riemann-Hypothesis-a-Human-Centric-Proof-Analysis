#!/usr/bin/env python3
"""Verify and rebuild the frozen Edition 16 bundle on an independent machine."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
from pypdf import PdfReader
import re
import subprocess
import sys
import zipfile

EDITION_DIGEST = "3924c9b1e4b0186642816203cf44f0c914a7483f5e383a62010b0cc7208fe655"
EVIDENCE_COMMIT = "ebf0108750a35c3ab90ab6f613a320d9ef351695"
EXPECTED_COUNTS = {"W": 30, "C": 33, "T": 2, "missing": [], "qualifying_slots": 112}

def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def run(args, directory):
    result = subprocess.run(args, cwd=directory, check=True, text=True, capture_output=True)
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)
    return result.stdout

def extract(zip_path, target):
    target.mkdir(parents=True, exist_ok=False)
    with zipfile.ZipFile(zip_path) as archive:
        for info in archive.infolist():
            name = PurePosixPath(info.filename)
            if name.is_absolute() or ".." in name.parts or "\\" in info.filename or ":" in info.filename:
                raise ValueError(f"Unsafe archive member: {info.filename}")
        archive.extractall(target)

def verify_manifest(path):
    records = path.read_text(encoding="utf8").splitlines()
    for line in records:
        expected, name = line.split("  ", 1)
        target = (path.parent / name).resolve()
        if not target.is_relative_to(path.parent.resolve()) or digest(target) != expected:
            raise ValueError(f"Checksum mismatch: {name}")
    return len(records)

def normalized_pages(path):
    return [" ".join(page.extract_text().split()) for page in PdfReader(path).pages]

def rebuild(bundle, output, repo, tex, cached):
    if digest(bundle) != EDITION_DIGEST:
        raise ValueError("Edition 16 bundle SHA-256 mismatch.")
    revision = run(["git", "rev-parse", "HEAD"], repo).strip()
    if revision != EVIDENCE_COMMIT:
        raise ValueError(f"Expected evidence revision {EVIDENCE_COMMIT}, found {revision}.")
    git_log = run([sys.executable, "-B", "manuscript/trace/verify.py"], repo)
    extract(bundle, output)
    top_count = verify_manifest(output / "CHECKSUMS.txt")
    source = output / "source"
    extract(output / "Trace-16-source.zip", source)
    evidence_count = verify_manifest(source / "SHA256SUMS.txt")
    freeze = json.loads((output / "verification.json").read_text(encoding="utf8"))
    names = ["study.py", "compare.py", "extensions.py", "sensitivity.py",
             "model-study.py", "evidence/verify.py"]
    generated = ["chronology.json", "historical.html", "comparisons.html", "witnesses.html"]
    frozen = {name: digest(source / name) for name in generated}
    logs = {name: run([sys.executable, "-B", name], source) for name in names}
    for name, initial in frozen.items():
        if digest(source / name) != initial:
            raise ValueError(f"Generated evidence changed: {name}.")
    dates = json.loads((source / "chronology.json").read_text(encoding="utf8"))
    if dates["cutoffs"]["2019"] != EXPECTED_COUNTS:
        raise ValueError("The 2019 count does not match Edition 16.")
    args = [tex, "--keep-logs", "main.tex"]
    if cached:
        args.insert(1, "--only-cached")
    logs["tectonic"] = run(args, source)
    build_log = (source / "main.log").read_text(encoding="utf8", errors="replace")
    if re.search(r"overfull|missing character|undefined|multiply defined|latex warning", build_log, re.I):
        raise ValueError("LaTeX log contains a layout, reference or glyph warning.")
    rebuilt = source / "main.pdf"
    actual = normalized_pages(rebuilt)
    expected = normalized_pages(output / "Trace-16.pdf")
    if len(actual) != 82 or actual != expected:
        differences = [i for i, pair in enumerate(zip(actual, expected), 1) if pair[0] != pair[1]]
        raise ValueError(f"PDF mismatch: {len(actual)} pages; first differing pages {differences[:10]}.")
    logs["atlas"] = run([sys.executable, "-B", "check_atlas.py", "main.pdf",
                         "evidence/methods/register.json"], source)
    receipt = {"platform": sys.platform, "evidence_commit": revision, "bundle_sha256": EDITION_DIGEST,
               "checksummed_bundle_files": top_count, "checksummed_source_files": evidence_count,
               "pages": len(actual), "page_text_match": True,
               "original_pdf_sha256": freeze["pdf"], "rebuilt_pdf_sha256": digest(rebuilt),
               "git_evidence_log": git_log, "build_logs": logs}
    (output / "cloud-build-receipt.json").write_text(json.dumps(receipt, indent=2), encoding="utf8")
    print(f"Edition 16 verified at {revision}. All {len(actual)} rebuilt pages match.")
    print(rebuilt)

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("bundle", type=lambda arg: Path(arg).resolve())
    cli.add_argument("output", type=lambda arg: Path(arg).resolve())
    cli.add_argument("evidence_checkout", type=lambda arg: Path(arg).resolve())
    cli.add_argument("--tectonic", default="tectonic")
    cli.add_argument("--only-cached", action="store_true")
    args = cli.parse_args()
    rebuild(args.bundle, args.output, args.evidence_checkout, args.tectonic, args.only_cached)
