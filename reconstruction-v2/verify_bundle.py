"""Check the SHA-256 and byte count of every extracted historical-audit payload."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath


def safe_path(name):
    parts = PurePosixPath(name)
    if parts.is_absolute() or not parts.parts or "\\" in name or ":" in name or ".." in parts.parts or str(parts) != name:
        raise ValueError(f"Invalid manifest path: {name!r}")
    return parts


def verify(root):
    manifest = json.loads((root / "MANIFEST.json").read_text(encoding="utf-8"))
    if manifest["release"] != "40e56bab026552e089d7afcfeff08d2defb9c005":
        raise ValueError("Different source release in manifest")
    records = manifest["files"]
    names = set()
    for record in records:
        name = record["path"]
        if name in names or name == "MANIFEST.json":
            raise ValueError(f"Duplicate or recursive manifest path: {name}")
        names.add(name)
        path = root / safe_path(name)
        content = path.read_bytes()
        if len(content) != record["bytes"] or hashlib.sha256(content).hexdigest() != record["sha256"]:
            raise ValueError(f"File length or SHA-256 differs: {name}")
    if not records:
        raise ValueError("Empty manifest")
    return len(records)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path.cwd())
    args = parser.parse_args()
    try:
        count = verify(args.root)
    except (ValueError, OSError, KeyError) as error:
        raise SystemExit(f"FAIL: {error}") from None
    print(f"Verified {count} payload files against MANIFEST.json")
