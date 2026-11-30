"""Acquire pinned inputs for the local all-project graph and source inventory.

Run: python analysis/extract_inputs.py [all|graph|source] [--out DIRECTORY]
Existing valid files are reused. Downloads go to temporary files until a full
SHA-256 check succeeds; the user's system network configuration is untouched.
"""

import argparse
import hashlib
import os
import shutil
import tempfile
import urllib.request
from pathlib import Path

from audit_source import PART_HASHES
from extract_graph import GRAPH_URL


GRAPH_HASH = "e36b1a4774c55d042706f5f3bacdefc411d5baa9b7c2d32c51855bcfcfca4c96"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def acquire(url, target, expected):
    if target.exists() and digest(target) == expected:
        print("Verified", target.name)
        return
    fd, filename = tempfile.mkstemp(dir=target.parent, suffix=".download")
    temporary = Path(filename)
    try:
        with os.fdopen(fd, "wb") as out:
            request = urllib.request.Request(url, headers={"User-Agent": "RH-research-inventory/1.0"})
            with urllib.request.urlopen(request, timeout=60) as response:
                shutil.copyfileobj(response, out, length=1024 * 1024)
        if digest(temporary) != expected:
            raise ValueError(f"Checksum mismatch for {target.name}")
        temporary.replace(target)
        print("Downloaded and verified", target.name)
    finally:
        temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selection", choices=["all", "graph", "source"], default="all", nargs="?")
    parser.add_argument("--out", type=Path, default=Path(__file__).parent / "data")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    if args.selection in {"all", "graph"}:
        acquire(GRAPH_URL, args.out / GRAPH_URL.rsplit("/", 1)[1], GRAPH_HASH)
    if args.selection in {"all", "source"}:
        for number, expected in enumerate(PART_HASHES, 1):
            name = f"lean.tar.gz.part{number:02d}"
            acquire(f"https://alpo.ge/{name}", args.out / name, expected)


if __name__ == "__main__":
    main()
