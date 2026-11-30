"""Replay the source-selected pole-removal junction on the original graph and source kit."""
import csv
import hashlib
import io
import json
import lzma
import sqlite3
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
path = "lean/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean"
chain = [519505, 519508, 519510, 519483, 519471, 552455]
database = root / "analysis/results/rankings.sqlite"
with sqlite3.connect(f"{database.as_uri()}?mode=ro", uri=True) as db:
    for a, b in zip(chain, chain[1:]):
        edge = db.execute("SELECT kind_mask FROM edges WHERE prerequisite=? AND consumer=?", (a, b)).fetchone()
        if edge is None or edge[0] & 2 != 2:
            raise ValueError(f"Missing proof-body reference {a} -> {b}")
    for node in chain:
        if db.execute("SELECT target_mask FROM scores WHERE id=?", (node,)).fetchone() != (31,):
            raise ValueError(f"Export reachability changed at {node}")
archive = root / "proof-comprehension-v5/.build/formal/formal-proof-sources.zip"
with zipfile.ZipFile(archive) as kit:
    with io.TextIOWrapper(kit.open("project/files.tsv"), encoding="utf-8", newline="") as f:
        entry = next(row for row in csv.DictReader(f, delimiter="\t") if row["path"] == path)
    block = lzma.decompress(kit.read(f"project/blocks/{int(entry['block']):03d}.xz"))
    offset, size = int(entry["offset"]), int(entry["bytes"])
    source = block[offset:offset + size]
if hashlib.sha256(source).hexdigest() != entry["sha256"]:
    raise ValueError("Source bytes did not match archive manifest")
lines = source.decode().splitlines()
markers = {149: "Function.update", 167: "riemannZeta_residue_one", 168: "eulerMascheroniConstant", 191: "g w ≠ 0 ↔ riemannZeta w ≠ 0", 196: "riemannZeta_one_ne_zero", 204: "poleData_abstract", 226: "hm.trans (hgz ρ)"}
for n, text in markers.items():
    if text not in lines[n - 1]:
        raise ValueError(f"Changed text at {path}:{n}")
print(json.dumps({"chain": chain, "mask": 31, "source_sha256": entry["sha256"], "checked_lines": list(markers)}, sort_keys=True))
