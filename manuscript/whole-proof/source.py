"""Authenticate source bytes, check command spans and locate possible inner steps."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path
import re
import subprocess

from paths import check, HASHES

PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
TOKENS = re.compile(rb"(?<![\w'.\x80-\xff])(?:have|let|suffices|obtain|choose|calc|"
                    rb"generalize|by_cases|rcases|induction|refine|apply|specialize|"
                    rb"exact|rw|simpa|constructor|cases)(?![\w'\x80-\xff])")


def write_source(repo, tables, out):
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check(tables / "decls.csv.gz", HASHES["decls.csv.gz"])
    git = ["git", "-C", str(repo)]
    assert subprocess.check_output(git + ["rev-parse", "HEAD"]).decode().strip() == PIN
    tree = subprocess.check_output(git + ["ls-tree", "-rz", PIN])
    spans = {}
    with gzip.open(tables / "decls.csv.gz", "rt", newline="", encoding="utf8") as rows:
        for rec in csv.DictReader(rows):
            spans.setdefault(rec["file"], []).append((int(rec["start_line"]), int(rec["end_line"])))
    out.mkdir(parents=True, exist_ok=True)
    citations = json.loads((Path(__file__).resolve().parents[1] / "v2/spans.json").read_text())
    files = lines = hits = commands = checked = 0
    with (out / "files.csv").open("w", encoding="utf8", newline="") as ff, \
            (out / "markers.csv.gz").open("wb") as raw, \
            gzip.GzipFile(filename="", mode="wb", fileobj=raw, compresslevel=3, mtime=0) as markers:
        writer = csv.writer(ff, lineterminator="\n")
        writer.writerow(["file_id", "file", "physical_lines", "git_blob", "sha256"])
        markers.write(b"file_id,line,byte_column,marker\n")
        for entry in tree.rstrip(b"\0").split(b"\0"):
            meta, path = entry.decode().split("\t", 1)
            mode, kind, sha = meta.split()
            assert mode == "100644" and kind == "blob"
            data = (repo / path).read_bytes()
            assert hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == sha, path
            if not path.endswith(".lean"):
                continue
            assert path.startswith("src/")
            files += 1
            count = data.count(b"\n") + int(bool(data) and not data.endswith(b"\n"))
            writer.writerow([files, path[4:], count, sha, hashlib.sha256(data).hexdigest()])
            lines += count
            if path in citations:
                card = citations.pop(path)
                assert hashlib.sha256(data).hexdigest() == card["sha256"] and count == card["count"]
                for location in card["locations"]:
                    a, b = location["lines"]
                    assert 1 <= a <= b <= count
                    checked += 1
            for start, stop in spans.pop(path, []):
                assert 1 <= start <= stop <= count, (path, start, stop)
                commands += 1
            # Search the file once. Comments, quotations and unlisted terms are
            # intentional review caveats. These addresses do not define operations.
            pos = 0
            line = 1
            buf = bytearray()
            for m in TOKENS.finditer(data):
                line += data.count(b"\n", pos, m.start())
                pos = m.start()
                column = pos - data.rfind(b"\n", 0, pos)
                buf.extend(b"%d,%d,%d,%s\n" % (files, line, column, m[0]))
                hits += 1
            markers.write(buf)
    assert not citations and checked == 363
    assert not spans and (files, lines, commands) == (175187, 17374215, 1063284)
    receipt = dict(pin=PIN, lean_files=files, physical_lines=lines,
                   command_ranges_checked=commands, v2_cited_ranges=checked, lexical_markers=hits)
    print(receipt)
    (out / "source.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("tables", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    write_source(args.repo, args.tables, args.out)
