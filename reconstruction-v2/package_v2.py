"""Publish a deterministic ZIP of the v2 reconstruction results and its small inputs."""
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
EXTERNAL = (
    "analysis/audit_source.py", "analysis/restore_rankings.py", "analysis/publication/manifest.json",
    "analysis/data/graph_provenance.json", "proof-comprehension-v3/checks/verify_cones.py",
    "proof-comprehension-v3/checks/junction_paths.py", "proof-comprehension-v3/checks/obligations.tsv",
    "proof-comprehension-v5/formal-appendix.md", "proof-comprehension-v5/geometric-proofs.md",
    "reconstruction-v2/cone-replay/cone-receipt.json",
)
REGISTER = "cross-study-audit/update/historical-use-and-attribution.csv"


def read_payload():
    payload = {p: (ROOT / p).read_bytes() for p in EXTERNAL}
    for path in sorted(HERE.iterdir()):
        if path.is_file() and path.suffix in {".md", ".json", ".csv", ".txt", ".py"}:
            payload[path.relative_to(ROOT).as_posix()] = path.read_bytes()
    payload["README.md"] = payload.pop("reconstruction-v2/BUNDLE-README.md",
                                       (ROOT / "README.md").read_bytes() if (ROOT / "README.md").is_file() else b"")
    if not payload["README.md"] or b"Historical reconstruction of the Alp" not in payload["README.md"]:
        raise ValueError("Missing bundle README")
    required = {"reconstruction-v2/" + name for name in (
        "operations-v2.csv", "junctions-v2.csv", "rh-methods.csv", "rh-junctions.csv",
        "final-scoreboard.md", "specialist-import-boundary.md", "notion-readback.json",
        "check-v2.py", "G17-common-host.md", "G31-writeup.md", "independent-paths.json")}
    if required - payload.keys():
        raise ValueError(f"Missing required evidence: {sorted(required - payload.keys())}")
    stream = io.StringIO(newline="")
    with (ROOT / REGISTER).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        writer = csv.DictWriter(stream, reader.fieldnames, lineterminator="\n")
        writer.writeheader()
        kept = [row for row in reader if row["inventory"].startswith("RH")]
        if not kept:
            raise ValueError("Missing RH historical register")
        writer.writerows(kept)
    payload[REGISTER] = stream.getvalue().encode("utf-8")
    return payload


def archive_entry(archive, name, contents):
    entry = zipfile.ZipInfo(name, date_time=(2026, 11, 29, 0, 0, 0))
    entry.create_system = 3
    entry.external_attr = 0o100644 << 16
    archive.writestr(entry, contents, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def build():
    payload = read_payload()
    records = [dict(path=n, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
               for n, b in sorted(payload.items())]
    manifest = dict(release=PIN, hash_algorithm="SHA-256", files=records)
    payload["MANIFEST.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    destination = HERE / "rh-historical-reconstruction-v2.zip"
    with tempfile.TemporaryDirectory(dir=HERE) as temp:
        temp = Path(temp)
        candidate = temp / destination.name
        with zipfile.ZipFile(candidate, "w") as out:
            for name, contents in sorted(payload.items()):
                archive_entry(out, name, contents)
        fresh = temp / "fresh"
        with zipfile.ZipFile(candidate) as arch:
            if arch.testzip() is not None or sorted(arch.namelist()) != sorted(payload):
                raise ValueError("Invalid ZIP members or CRC")
            arch.extractall(fresh)
        audit = fresh / "reconstruction-v2"
        subprocess.run([sys.executable, str(audit / "verify_bundle.py"), str(fresh)], check=True)
        command = [sys.executable, str(audit / "check-v2.py"), str(audit / "operations-v2.csv"),
                   str(audit / "junctions-v2.csv"), "--crosswalk", str(audit / "rh-methods.csv"), "--negative-controls"]
        db = ROOT / "analysis/results/rankings.sqlite"
        sources = ROOT / "proof-comprehension-v5/.build/formal/formal-proof-sources.zip"
        if db.exists() and sources.exists():
            command += ["--database", str(db), "--archive", str(sources)]
        subprocess.run(command, check=True)
        candidate.replace(destination)
    print(json.dumps(dict(file=destination.name, bytes=destination.stat().st_size,
                          sha256=hashlib.sha256(destination.read_bytes()).hexdigest(), payload_files=len(records))))


if __name__ == "__main__":
    build()
