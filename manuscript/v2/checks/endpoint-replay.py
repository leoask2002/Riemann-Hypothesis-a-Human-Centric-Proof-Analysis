"""Replay the five-export cut against two compiled projections and pinned source.

Run from any directory with Python 3.10+. Optional full replay. Inputs are the existing research
checkout. The TSV on stdout is a complete list of the surviving directed pairs.
No compiler run is implied by this comparison of previously extracted data.
"""
from collections import Counter
import csv
import gzip
from hashlib import sha256
import lzma
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[3]
ROOTS = tuple(range(1022210, 1022215))
BOUNDARY = 1063436
PROOF = 514633
STATEMENT = 514599
DB = ROOT / "analysis/results/rankings.sqlite"
ARCHIVE = ROOT / "proof-comprehension-v5/.build/formal/project"


def traverse(db, root, use_body_only):
    seen = set()
    edges = {}
    stack = [root]
    while stack:
        target = stack.pop()
        if target in seen:
            continue
        seen.add(target)
        for source, mask in db.execute(
            "select prerequisite,kind_mask from edges where consumer=?", (target,)
        ):
            if (source, target) == (PROOF, BOUNDARY) or (use_body_only and not mask & 2):
                continue
            edges[source, target] = mask
            stack.append(source)
    return seen, edges


def confirm_source(nodes):
    needed = {"lean/src/" + file for _, file, _ in nodes.values()}
    files = {}
    with (ARCHIVE / "files.tsv").open(encoding="utf-8") as index:
        for item in csv.DictReader(index, delimiter="\t"):
            if item["path"] in needed:
                files[item["path"]] = item
    assert set(files) == needed
    for path, item in files.items():
        block = ARCHIVE / "blocks" / f"{int(item['block']):03}.xz"
        raw = lzma.decompress(block.read_bytes())
        start = int(item["offset"])
        content = raw[start:start + int(item["bytes"])]
        assert sha256(content).hexdigest() == item["sha256"]
        lines = content.decode("utf-8").splitlines()
        for name, file, line in nodes.values():
            if path == "lean/src/" + file:
                assert name.rsplit(".", 1)[-1] in lines[line - 1], (name, line)
    return len(files)


def shore_pairs(nodes):
    by_name = {name.encode(): n for n, (name, _, _) in nodes.items()}
    masks = {}
    helpers = {}
    with gzip.open(ROOT / "analysis/data/shore-v0.2.1/decl_edges.csv.gz", "rb") as data:
        for row in data:
            # Shore records the consumer first. Skip unrelated raw rows early.
            consumer, _, tail = row.rstrip(b"\r\n").partition(b",")
            if consumer not in by_name:
                continue
            _, source, _, kind = tail.split(b",", 3)
            if source in by_name:
                pair = by_name[source], by_name[consumer]
                masks[pair] = masks.get(pair, 0) | {b"type": 1, b"value": 2}[kind]
            elif source in (b"Claim.HalfPlane._proof_1", b"RiemannZetaZerosOnLine._proof_1"):
                owner = by_name[source.rsplit(b".", 1)[0]]
                helpers[owner, by_name[consumer]] = kind
    return masks, helpers


def run():
    db = sqlite3.connect(DB.resolve().as_uri() + "?mode=ro", uri=True)
    assert set(db.execute("select prerequisite,kind_mask from edges where consumer=?", (BOUNDARY,))) == {(PROOF, 2), (STATEMENT, 1)}
    assert db.execute("select name from nodes where id=?", (PROOF,)).fetchone()[0] == "UpperTheory.FinalTheorems.everyCharacter"
    paths = [traverse(db, r, False) for r in ROOTS]
    bodies = [traverse(db, r, True) for r in ROOTS]
    edges = {pair: mask for _, pairs in paths for pair, mask in pairs.items()}
    ids = set.union(*(seen for seen, _ in paths))
    nodes = {n: db.execute("select name,file,line from nodes where id=?", (n,)).fetchone() for n in ids}
    assert [len(seen) for seen, _ in paths] == [6, 7, 5, 15, 8]
    assert [len(seen) for seen, _ in bodies] == [6, 6, 2, 12, 6]
    assert len(nodes) == 27 and Counter(edges.values()) == {1: 7, 2: 27, 3: 7}
    assert len(set.union(*(seen for seen, _ in bodies))) == 23
    assert len(set.union(*(set(pairs) for _, pairs in bodies))) == 31
    differing = {row[0] for row in db.execute("select id from scores where target_mask between 1 and 30")}
    assert len(differing) == 25 and ids - differing == {BOUNDARY, STATEMENT}
    files = confirm_source(nodes)
    direct, helpers = shore_pairs(nodes)
    owner_only = {(514613, 514614), (514613, 514615),
                  (1063432, 1063433), (1063432, 1063434), (1063432, 1063435)}
    assert len(direct) == 36 and set(edges) - set(direct) == owner_only
    assert all(edges[pair] == mask for pair, mask in direct.items())
    assert all(helpers[pair] == b"value" and edges[pair] == 2 for pair in owner_only)
    with (ROOT / "backwards-audit/explicit-pairs.csv").open(encoding="utf-8") as stream:
        previous = {(int(r["producer"]), int(r["consumer"])): r["tier"] for r in csv.DictReader(stream)}
    old_nodes = Counter()
    for part in (1, 2):
        with gzip.open(ROOT / f"backwards-audit/declarations-{part}.csv.gz", "rt", encoding="utf-8") as stream:
            for r in csv.DictReader(stream):
                if int(r["declaration_id"]) in ids:
                    old_nodes[r["reverse_index_status"]] += 1
    assert sum(old_nodes.values()) == len(ids)
    print(f"27 declarations in {files} source files; 41 owner pairs; 36 named Shore pairs")
    print("Old declaration tags:", dict(old_nodes))
    print("Old pair tags:", dict(Counter(previous.get(pair, 'absent') for pair in edges)))
    print("producer\tconsumer\tkind\tprojection\tproducer_name\tconsumer_name")
    for (source, target), mask in sorted(edges.items(), key=lambda item: item[0][::-1]):
        print(source, target, {1: "type", 2: "body", 3: "both"}[mask],
              "folded _proof_1" if (source, target) in owner_only else "both graphs",
              nodes[source][0], nodes[target][0], sep="\t")
    db.close()


if __name__ == "__main__":
    run()
