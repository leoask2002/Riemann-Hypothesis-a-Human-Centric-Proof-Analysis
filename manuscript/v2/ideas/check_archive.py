"""Check the cited files against all 14 parts of the pinned source archive, without extraction."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import tarfile
from urllib.parse import unquote

ARCHIVE = "9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc"
DIRECTORY = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("parts", type=Path, help="Directory with lean.tar.gz.part01 through .part14")
    args = ap.parse_args()
    files = json.loads((DIRECTORY / "files.json").read_text(encoding="utf-8"))
    target = files["files"]
    raw_data = (DIRECTORY / "catalogue.json").read_text(encoding="utf-8")
    anchor = rf'https://github.com/leanprover-community/riemann-hypothesis/blob/{files["revision"]}/src/([^" #)]+\.lean)#L(\d+)(?:-L(\d+))?'
    loc = set(re.findall(anchor, raw_data))
    pins = {}
    for path, first, last in loc:
        pins.setdefault("lean/src/" + unquote(path), set()).add((int(first), int(last or first)))
    if set(pins) != set(target) or len(loc) != 176:
        raise ValueError("Different source roster")
    buf = io.BytesIO()
    for i in range(1, 15):
        with (args.parts / f"lean.tar.gz.part{i:02}").open("rb") as part:
            for block in iter(lambda: part.read(1024 * 1024), b""):
                buf.write(block)
    if hashlib.sha256(buf.getbuffer()).hexdigest() != ARCHIVE:
        raise ValueError("Archive digest mismatch")
    buf.seek(0)
    checked = set()
    line_hashes = []
    with tarfile.open(fileobj=buf, mode="r|gz", bufsize=1024 * 1024) as tar:
        for member in tar:
            if member.name not in pins:
                continue
            if not member.isfile() or member.name in checked:
                raise ValueError(f"Unexpected entry for {member.name}")
            file_info = target[member.name]
            data = tar.extractfile(member).read()
            if hashlib.sha256(data).hexdigest() != file_info["sha256"]:
                raise ValueError(f"Source digest differs for {member.name}")
            lines = data.splitlines(keepends=True)
            if len(lines) != file_info["lines"]:
                raise ValueError(f"Line count differs for {member.name}")
            for lo, hi in pins[member.name]:
                if not 1 <= lo <= hi <= len(lines):
                    raise ValueError(f"Invalid location in {member.name}")
                fragment = b"".join(lines[lo-1:hi])
                line_hashes.append(f"{member.name}#{lo}-{hi} {hashlib.sha256(fragment).hexdigest()}")
            checked.add(member.name)
    if checked != set(target):
        raise ValueError("Archive missing cited files")
    digest = hashlib.sha256("\n".join(sorted(line_hashes)).encode()).hexdigest()
    print(f"14 archive parts, {len(checked)} file hashes, {len(line_hashes)} source spans, SHA-256 of span table {digest}")
    print("This checks source identity and positions. It does not check the inference between locations.")


if __name__ == "__main__":
    main()

