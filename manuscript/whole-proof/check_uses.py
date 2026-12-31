"""Refetch the immutable Mathlib revisions and check passage and target locators."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import urllib.request

HERE = Path(__file__).resolve().parent


def spans(spec, lines):
    for item in spec.split():
        a, b = map(int, item.split("-"))
        assert 1 <= a <= b <= len(lines)
        yield from lines[a-1:b]


def main(cache, results):
    import duckdb
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    cache.mkdir(exist_ok=True, parents=True)
    db = duckdb.connect()
    db.read_parquet(str(results / "declarations.parquet")).create_view("decls")
    with (HERE / "applications.csv").open(encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        sha, path = r["revision"], r["path"]
        assert re.fullmatch("[0-9a-f]{40}", sha)
        assert re.fullmatch("Mathlib/NumberTheory/(LSeries|Harmonic)/[A-Za-z]+[.]lean", path)
        assert r["date"] < "2026-11-20"
        item = cache / (sha + "-" + Path(path).name)
        if not item.exists():
            link = "https://raw.githubusercontent.com/leanprover-community/mathlib4/" + sha + "/" + path
            with urllib.request.urlopen(link, timeout=60) as response:
                data = response.read()
            assert hashlib.sha256(data).hexdigest() == r["sha256"]
            item.write_bytes(data)
        data = item.read_bytes()
        assert hashlib.sha256(data).hexdigest() == r["sha256"]
        quoted = "\n".join(spans(r["ranges"], data.decode().splitlines()))
        assert all(name in quoted for name in r["theorems"].split()), path
        for node, spec in [(r["declaration_id"], r["lines"]), r["consumer"].split()[:2]]:
            [(first, last)] = db.execute("select start_line,end_line from decls where declaration_id=?",
                                        [int(node)]).fetchall()
            a, b = map(int, spec.lstrip("L").split("-") if "-" in spec else [spec.lstrip("L")]*2)
            assert first <= a <= b <= last, (node, spec)
    print(f"{len(rows)} immutable source files and target/consumer spans checked")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("results", type=Path)
    args = p.parse_args()
    main(args.cache, args.results)
