"""Reassemble downloaded Alpöge ranking artifacts. Python 3.11+, standard library only."""
import argparse
import hashlib
import json
import os
import shutil
import tempfile
import zipfile
from pathlib import Path

BLOCK = 1024 * 1024


def checksum(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def restore(manifest, name, parts, output):
    bundle = manifest["artifacts"][name]
    dest = output / bundle["output"]
    if dest.exists():
        if dest.stat().st_size == bundle["output_bytes"] and checksum(dest) == bundle["output_sha256"]:
            print(f"Already verified: {dest}")
            return
        raise FileExistsError(f"Existing file differs from the manifest: {dest}")
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="rankings-restore-", dir=output) as tmp:
        compressed = Path(tmp) / bundle["stream"]
        joined = hashlib.sha256()
        with compressed.open("wb") as target:
            for record in bundle["parts"]:
                path = parts / record["filename"]
                if not path.exists():
                    raise FileNotFoundError(f"Missing part: {path}")
                if path.stat().st_size != record["bytes"] or checksum(path) != record["sha256"]:
                    raise ValueError(f"Part failed verification: {path}")
                with zipfile.ZipFile(path) as wrapper, wrapper.open("segment.bin") as payload:
                    for block in iter(lambda: payload.read(BLOCK), b""):
                        target.write(block)
                        joined.update(block)
        if compressed.stat().st_size != bundle["stream_bytes"] or joined.hexdigest() != bundle["stream_sha256"]:
            raise ValueError(f"Reassembled stream failed verification: {compressed.name}")
        if bundle["container"] == "zip":
            restored = Path(tmp) / bundle["output"]
            with zipfile.ZipFile(compressed) as archive, archive.open(bundle["output"]) as src, restored.open("wb") as out:
                shutil.copyfileobj(src, out, BLOCK)
        elif bundle["container"] == "unchanged":
            restored = compressed
        else:
            raise ValueError("Unrecognized container type")
        if restored.stat().st_size != bundle["output_bytes"] or checksum(restored) != bundle["output_sha256"]:
            raise ValueError(f"Final output failed verification: {dest.name}")
        # Both paths are on the same volume. Hard links publish the checked
        # file atomically without overwriting a concurrently created file.
        try:
            os.link(restored, dest)
        except FileExistsError:
            raise
        except OSError:
            # Some drives and network shares do not support hard links.
            with dest.open("xb") as output_file:
                try:
                    with restored.open("rb") as src:
                        shutil.copyfileobj(src, output_file, BLOCK)
                except BaseException:
                    output_file.close()
                    dest.unlink()
                    raise
    print(f"Verified: {dest} ({bundle['output_bytes']:,} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selection", choices=("database","table","all"))
    parser.add_argument("--parts", type=Path, default=Path.cwd(), help="folder containing the downloaded ZIP parts")
    parser.add_argument("--output", type=Path, default=Path.cwd(), help="where to place the restored database or table")
    parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name("manifest.json"))
    args = parser.parse_args()
    inventory = json.loads(args.manifest.read_text(encoding="utf-8"))
    for selection in (("database","table") if args.selection == "all" else (args.selection,)):
        restore(inventory,selection,args.parts,args.output)
