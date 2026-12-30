#!/usr/bin/env python3
"""Build the compact Edition 16 source and compare against the frozen reference."""
import argparse
import hashlib
import json
import logging
from pathlib import Path
import re
import sys

from rebuild_edition16 import digest, extract, normalized_pages, run

def check(checkout, evidence, output, cached):
    reference = json.loads((checkout / "reference-page-hashes.json").read_text(encoding="utf8"))
    if reference["edition"] != 16 or len(reference["pages"]) != 82:
        raise ValueError("Unexpected reference manifest.")
    commit = run(["git", "rev-parse", "HEAD"], evidence).strip()
    if commit != reference["evidence_commit"]:
        raise ValueError(f"Evidence checkout has a different revision: {commit}.")
    evidence_result = run([sys.executable, "-B", "manuscript/trace/verify.py"], evidence)
    bundle = checkout / "Trace-16-submission.zip"
    if digest(bundle) != reference["submission_sha256"]:
        raise ValueError("Compact source checksum mismatch.")
    extract(bundle, output)
    files = {f.relative_to(output).as_posix(): digest(f) for f in output.rglob("*") if f.is_file()}
    if files != reference["submission_files"]:
        raise ValueError("The source and figure manifest did not match.")
    command = ["tectonic", "--keep-logs", "main.tex"]
    if cached:
        command.insert(1, "--only-cached")
    run(command, output)
    log = (output / "main.log").read_text(encoding="utf8", errors="replace")
    if re.search(r"overfull|missing character|undefined|multiply defined|latex warning", log, re.I):
        raise ValueError("LaTeX log contains a layout, reference or glyph warning.")
    page_hashes = [hashlib.sha256(p.encode()).hexdigest() for p in normalized_pages(output / "main.pdf")]
    if page_hashes != reference["pages"]:
        indices = [i for i, pair in enumerate(zip(page_hashes, reference["pages"]), 1) if pair[0] != pair[1]]
        raise ValueError(f"Expected 82 matching pages, built {len(page_hashes)}. Differences: {indices[:10]}.")
    receipt = {"machine": sys.platform, "evidence_commit": commit,
               "submission_sha256": digest(bundle), "reference_pdf_sha256": reference["reference_pdf_sha256"],
               "rebuilt_pdf_sha256": digest(output / "main.pdf"), "pages": len(page_hashes),
               "all_pages_match": True, "verified_source_and_figures": len(files),
               "latex_warnings": [], "evidence_verification": evidence_result}
    (output / "build-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf8")
    print(json.dumps({k: v for k, v in receipt.items() if k != "evidence_verification"}, indent=2))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence_checkout", type=lambda s: Path(s).resolve())
    parser.add_argument("output", type=lambda s: Path(s).resolve())
    parser.add_argument("--only-cached", action="store_true")
    args = parser.parse_args()
    logging.getLogger("pypdf").setLevel(logging.ERROR)
    check(Path(__file__).resolve().parent, args.evidence_checkout, args.output, args.only_cached)
