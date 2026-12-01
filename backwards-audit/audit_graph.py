"""Rebuild the backwards audit from the authenticated project graph and source.

Run from the project: python backwards-audit/audit_graph.py
The SQLite inputs are opened read-only. The two declaration shards use the
same schema. Use --query SOURCE_ID CONSUMER_ID to explain any projected pair.
"""
import argparse
from array import array
from collections import Counter, defaultdict, deque
from contextlib import ExitStack
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import sqlite3
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
DATA = ROOT / "analysis/data"
DB = ROOT / "analysis/results/rankings.sqlite"
CARDS = ROOT / "reconstruction-v2/rh-methods.csv"
LEDGER = ROOT / "reconstruction-v3-4-followup/ledger-3-4a.csv"
EXPORTS = tuple(range(1022210, 1022215))
IDENTIFIER = rb"[A-Za-z_][A-Za-z_0-9'.]*"
FORWARD = re.compile(rb"(?m)^[ \t]*(?:theorem|lemma) +(" + IDENTIFIER
                     + rb") *: *(" + IDENTIFIER + rb") *:= *@?(" + IDENTIFIER
                     + rb")[ \t]*(?:--[^\r\n]*)?\r?$")


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def open_db():
    return sqlite3.connect(DB.resolve().as_uri() + "?mode=ro", uri=True)


def incoming(db, size):
    offsets, sources, kinds = array("I", [0]), array("I"), bytearray()
    pairs = db.execute(
        "SELECT consumer,prerequisite,kind_mask FROM edges ORDER BY consumer,prerequisite"
    )
    prev = (-1, -1)
    for target, source, kind in pairs:
        assert prev < (target, source) and 0 <= source < size and 0 <= target < size
        assert kind in (1, 2, 3)
        prev = (target, source)
        while len(offsets) <= target:
            offsets.append(len(sources))
        sources.append(source)
        kinds.append(kind)
    while len(offsets) <= size:
        offsets.append(len(sources))
    return offsets, sources, kinds


def traverse(roots, graph, body=False, removed=frozenset(), paths=False):
    offsets, sources, kinds = graph
    n = len(offsets) - 1
    distance = array("i", [-1]) * n
    successor = array("i", [-1]) * n if paths else None
    queue = deque(roots)
    for root in roots:
        distance[root] = 0
    while queue:
        target = queue.popleft()
        depth = distance[target] + 1
        for i in range(offsets[target], offsets[target + 1]):
            source = sources[i]
            if distance[source] >= 0 or (body and not kinds[i] & 2):
                continue
            if removed and (source, target) in removed:
                continue
            distance[source] = depth
            if successor is not None:
                successor[source] = target
            queue.append(source)
    return distance, successor


def relation(db, p, c):
    row = db.execute("SELECT kind_mask FROM edges WHERE prerequisite=? AND consumer=?", (p, c)).fetchone()
    return row[0] if row else 0


def write_csv(path, header, rows):
    with path.open("wb") as raw:
        if path.suffix == ".gz":
            zipped = gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0, compresslevel=6)
            with io.TextIOWrapper(zipped, encoding="utf-8", newline="") as out:
                w = csv.writer(out, lineterminator="\n")
                w.writerow(header)
                w.writerows(rows)
        else:
            with io.TextIOWrapper(raw, encoding="utf-8", newline="") as out:
                w = csv.writer(out, lineterminator="\n")
                w.writerow(header)
                w.writerows(rows)


def authenticate_source():
    sys.path.insert(0, str(ROOT / "analysis"))
    from audit_source import authenticated_parts, regular_members
    count = total = 0
    inputs = {}
    candidates = []
    with ExitStack() as stack:
        handles, parts = authenticated_parts(DATA, stack)
        for name, source in regular_members(handles):
            if name.endswith(".lean"):
                count += 1
                total += source.count(b"\n") + bool(source and not source.endswith(b"\n"))
                if name.startswith("lean/src/"):
                    cursor, line = 0, 1
                    for match in FORWARD.finditer(source):
                        line += source.count(b"\n", cursor, match.start())
                        cursor = match.start()
                        candidates.append([name[9:], line, *[s.decode("ascii") for s in match.groups()]])
            elif name in ("lean/lean-toolchain", "lean/lake-manifest.json"):
                inputs[name] = source.decode()
    return {"lean_files": count, "physical_lines": total, "parts": parts,
            "formal_environment": inputs, "literal_candidates": candidates}


def verify_aliases(db, graph, candidates):
    # Require the same named proposition dependency and a bare source proof term.
    # The graph does not disclose elaborated arguments or definitional reductions.
    literal = {(file, line): (name, statement, term) for file, line, name, statement, term in candidates}
    owners = defaultdict(list)
    for file, line, node, name, kind in db.execute("SELECT file,line,id,name,kind FROM nodes"):
        if (file, line) in literal:
            owners[file, line].append((node, name, kind))
    offsets, sources, kinds = graph
    accepted, rejected = {}, []
    for file, line, name, statement, term in candidates:
        row = [x for x in owners[file, line] if x[1].endswith("." + name) or x[1] == name]
        result = "source owner or kind not uniquely identified"
        matching = len(row) == 1 and row[0][2] in ("theorem", "lemma")
        node = row[0][0] if matching else None
        if matching:
            body = [sources[i] for i in range(offsets[node], offsets[node + 1]) if kinds[i] & 2]
            signature = [sources[i] for i in range(offsets[node], offsets[node + 1]) if kinds[i] & 1]
            result = "body or type has multiple or external references"
            if len(body) == len(signature) == 1:
                producer, prop = body[0], signature[0]
                pn, pf, pl = db.execute("SELECT name,file,line FROM nodes WHERE id=?", (producer,)).fetchone()
                sn = db.execute("SELECT name FROM nodes WHERE id=?", (prop,)).fetchone()[0]
                pd = [sources[i] for i in range(offsets[producer], offsets[producer + 1]) if kinds[i] & 1]
                candidate = literal.get((pf, pl))
                if (pn == term or pn.endswith("." + term)) and (sn == statement or sn.endswith("." + statement)) and pd == [prop] and candidate and statement == candidate[1]:
                    accepted[node] = (producer, prop, file, line)
                    continue
                result = "no verified shared proposition dependency and named proof"
        rejected.append((file, line, name, statement, term, node, result))
    return accepted, rejected


def audit(db, out, source_counts):
    cards = read_rows(CARDS)
    assert len(cards) == len({r["method_id"] for r in cards}) == 58
    historical = {(int(r["prerequisite_id"]), int(r["consumer_id"])) for r in cards}
    assert len(historical) == 56
    size = db.execute("SELECT COUNT(*) FROM nodes").fetchone()[0]
    graph = incoming(db, size)
    offsets, prereqs, kind_masks = graph
    target_rows = db.execute(
        "SELECT id,name,file,line FROM nodes WHERE file='Main.lean' AND id BETWEEN ? AND ? ORDER BY id",
        (EXPORTS[0], EXPORTS[-1])
    ).fetchall()
    assert [x[0] for x in target_rows] == list(EXPORTS)
    assert [x[3] for x in target_rows] == [4, 6, 8, 10, 12]
    distances = [traverse([root], graph)[0] for root in EXPORTS]
    nearest, successor = traverse(EXPORTS, graph, paths=True)
    body, _ = traverse(EXPORTS, graph, body=True)
    cut, _ = traverse(EXPORTS, graph, removed=historical)

    links = defaultdict(set)
    explicit = defaultdict(set)
    for item in cards:
        p, c = int(item["prerequisite_id"]), int(item["consumer_id"])
        assert relation(db, p, c) == int(item["edge_mask"])
        links[p].add(item["method_id"])
        links[c].add(item["method_id"])
        explicit[p, c].add(item["method_id"])
    ledger = [x for x in read_rows(LEDGER) if x["kind"] == "operation"]
    for item in ledger:
        p, c = (int(item[k]) if item[k].isdigit() else None for k in ("producer", "consumer"))
        if p is None or c is None:
            continue
        if relation(db, p, c):
            explicit[p, c].add(item["id"])
            links[p].add(item["id"])
            links[c].add(item["id"])

    # Explicit case cards include narrow graph witnesses. Their classification
    # still requires the source and mathematical argument in the audit note.
    extra = out / "pilot-anchors.csv"
    pilot = read_rows(extra) if extra.exists() else []
    semantic = defaultdict(set)
    for r in pilot:
        p, c = int(r["prerequisite"]), int(r["consumer"])
        assert int(r["expected_edge_mask"]) == relation(db, p, c), r
        links[p].add(r["operation"])
        links[c].add(r["operation"])
        semantic[p].add(r["disposition"])
        semantic[c].add(r["disposition"])
        if r["expected_edge_mask"] != "0":
            explicit[p, c].add(r["operation"])

    sys.path.insert(0, str(ROOT / "reconstruction-v3"))
    from inspect_release import lines
    source = lines("Main.lean")
    batch = {
        1022210: (1063437, "RiemannHypothesis", "rhOfAll"),
        1022211: (1063437, "RiemannZetaZerosOnLine", "rhOfAll"),
        1022212: (1063436, "DirichletLNonvanishingRightOfHalf", "allChi"),
        1022213: (1063439, "DirichletLZerosOnLine", "claimAll.2.1"),
        1022214: (1063438, "PrimitiveDirichletLZerosOnLine", "critAll"),
    }
    wrappers = []
    for node, name, file, line in target_rows:
        producer, statement, term = batch[node]
        assert source[line - 1].strip() == f"theorem {name} : {statement} := {term}"
        assert relation(db, producer, node) & 2
        wrappers.append((node, producer, statement, term, "checked literal forwarding/projection; preserve output predicate"))
        explicit[producer, node].add("J27")
        semantic[node].add("public_wrapper_checked")
        links[producer].add("J27")
        links[node].add("J27")
    write_csv(out / "wrapper-memberships.csv", ["consumer", "producer", "statement", "term", "disposition"], wrappers)
    aliases, rejected = verify_aliases(db, graph, source_counts.get("literal_candidates", ()))
    accepted_in_cone = {node: row for node, row in aliases.items() if nearest[node] >= 0}
    write_csv(out / "exact-alias-memberships.csv", ["consumer", "producer", "proposition", "file", "line"],
              ((node, *row) for node, row in sorted(accepted_in_cone.items())))
    write_csv(out / "forwarding-exceptions.csv", ["file", "line", "name", "statement", "term", "declaration_id", "reason"],
              (row for row in rejected if row[-2] is None or nearest[row[-2]] >= 0))
    for node, (producer, proposition, _, _) in accepted_in_cone.items():
        for p, c, note in ((producer, node, "checked bare theorem forwarding"),
                           (proposition, node, "same named proposition dependency")):
            explicit[p, c].add("B00")
            links[p].add("B00")
            links[c].add("B00")
            semantic[node].add(note)

    counts, masks, kind_counts, typed, discrepancies = Counter(), Counter(), Counter(), Counter(), Counter()
    header = ["declaration_id", "name", "kind", "file", "line", "export_mask", "min_distance",
              "nearest_next_consumer", "via_body_only", "survives_56_pair_cut", "operation_occurrences", "pilot_disposition",
              "reverse_index_status"]
    with ExitStack() as stack:
        writers = []
        for i in (1, 2):
            raw = stack.enter_context((out / f"declarations-{i}.csv.gz").open("wb"))
            gzip_stream = stack.enter_context(gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0))
            txt = stack.enter_context(io.TextIOWrapper(gzip_stream, encoding="utf-8", newline=""))
            writer = csv.writer(txt, lineterminator="\n")
            writer.writerow(header)
            writers.append(writer)
        query = ("SELECT id,name,kind,file,line,target_mask,target_distance "
                 "FROM nodes JOIN scores USING(id) ORDER BY id")
        for i, row in enumerate(db.execute(query)):
            node, name, kind, file, line, frozen_mask, frozen_distance = row
            assert i == node
            steps = [d[i] for d in distances]
            mask = sum((1 << j) for j, d in enumerate(steps) if d >= 0)
            distance = min((d for d in steps if d >= 0), default=-1)
            assert distance == nearest[node]
            discrepancies["mask"] += mask != frozen_mask
            discrepancies["distance"] += distance != frozen_distance
            masks[mask] += 1
            if not mask:
                continue
            kind_counts[kind] += 1
            counts["edges"] += offsets[node + 1] - offsets[node]
            counts["body_nodes"] += body[node] >= 0
            counts["cut_nodes"] += cut[node] >= 0
            counts["linked_nodes"] += node in links
            counts["pilot_nodes"] += node in semantic
            typed.update(kind_masks[offsets[node]:offsets[node + 1]])
            if node in batch:
                status = "checked_public_forwarding"
            elif node in accepted_in_cone:
                status = "checked_bare_theorem_forwarding"
            elif node in semantic:
                status = "bounded_source_review"
            else:
                status = "anchor_occurrence_only" if node in links else "unassigned_semantic_review"
            writers[node >= size // 2].writerow(
                [node, name, kind, file, line, mask, distance, successor[node], int(body[node] >= 0), int(cut[node] >= 0),
                 "|".join(sorted(links.get(node, ()))), "|".join(sorted(semantic.get(node, ()))), status]
            )

    assert size == 1063440 and len(prereqs) == 10944946
    assert dict(discrepancies) == {"mask": 0, "distance": 0}
    union = sum(v for k, v in masks.items() if k)
    assert union == 807003 and counts["body_nodes"] == 801901 and counts["cut_nodes"] == 464354
    assert counts["edges"] == 8197645
    if source_counts:
        assert (source_counts["lean_files"], source_counts["physical_lines"]) == (175187, 17374215)
    pilot_pairs = defaultdict(set)
    for r in pilot:
        p, c = int(r["prerequisite"]), int(r["consumer"])
        pilot_pairs[p, c].add(r["disposition"])
    for node, (producer, *_) in batch.items():
        pilot_pairs[producer, node].add("checked literal forwarding/projection")
    for node, (producer, proposition, _, _) in accepted_in_cone.items():
        pilot_pairs[producer, node].add("checked bare theorem forwarding")
        pilot_pairs[proposition, node].add("same named proposition dependency")
    write_csv(out / "explicit-pairs.csv", ["producer", "consumer", "kind_mask", "operation_ids",
              "tier", "semantic_disposition"], (
        (p, c, relation(db, p, c), "|".join(sorted(ids)),
         "frozen_example" if (p, c) in historical else "later_example",
         "|".join(sorted(pilot_pairs[p, c])) if (p, c) in pilot_pairs else "example_reference_only")
        for (p, c), ids in sorted(explicit.items())
    ))
    both_inside = sum(any(d[c] >= 0 for d in distances) for p, c in explicit)
    pilot_inside = sum(any(d[c] >= 0 for d in distances) and (p, c) in explicit for p, c in pilot_pairs)
    receipt = {
        "release": PIN, "external_boundary": "Mathlib and Lean core excluded in project projection",
        "roots": target_rows, "source_census": source_counts, "release_nodes": size,
        "release_pairs": len(prereqs), "union_nodes": union, "union_pairs": counts["edges"],
        "all_five_nodes": masks[31], "body_only_reachable": counts["body_nodes"],
        "lost_in_body_only": union - counts["body_nodes"], "after_historical_cut": counts["cut_nodes"],
        "cut_pair_count": len(historical), "cut_card_count": len(cards), "mask_histogram": dict(masks),
        "union_kind_histogram": dict(kind_counts), "edge_kind_histogram": dict(typed),
        "compared_masks_and_distances": size, "discrepancies": dict(discrepancies),
        "declarations_linked_as_examples": counts["linked_nodes"],
        "pilot_source_anchors": counts["pilot_nodes"],
        "checked_wrapper_memberships": len(batch), "pilot_pair_dispositions": pilot_inside,
        "exact_alias_memberships_in_cone": len(accepted_in_cone),
        "forwarding_proposals_release_wide": len(source_counts.get("literal_candidates", ())),
        "forwarding_rejected_release_wide": len(rejected),
        "declarations_unassigned_to_operations": union - counts["linked_nodes"],
        "explicit_pairs_in_cone": both_inside, "pairs_without_even_an_example_tag": counts["edges"] - both_inside,
        "pairs_without_pair_level_review": counts["edges"] - pilot_inside,
        "inputs": {str(p.relative_to(ROOT)): sha(p) for p in (CARDS, LEDGER, DB, DATA / "alp-declaration-graph.json.gz")},
        "outputs": {p.name: sha(p) for p in sorted(out.glob("declarations-*.csv.gz"))},
    }
    receipt["outputs"]["explicit-pairs.csv"] = sha(out / "explicit-pairs.csv")
    receipt["outputs"]["wrapper-memberships.csv"] = sha(out / "wrapper-memberships.csv")
    receipt["outputs"]["exact-alias-memberships.csv"] = sha(out / "exact-alias-memberships.csv")
    receipt["outputs"]["forwarding-exceptions.csv"] = sha(out / "forwarding-exceptions.csv")
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--reuse-source-census", type=Path)
    parser.add_argument("--source-census-only", action="store_true")
    parser.add_argument("--query", type=int, nargs=2, metavar=("SOURCE_ID", "CONSUMER_ID"))
    args = parser.parse_args()
    if args.source_census_only:
        args.out.mkdir(exist_ok=True, parents=True)
        (args.out / "source-receipt.json").write_text(
            json.dumps({"source_census": authenticate_source()}, indent=2) + "\n", encoding="utf-8"
        )
        return
    with open_db() as db:
        if args.query:
            p, c = args.query
            mask = relation(db, p, c)
            links = [r for r in read_rows(args.out / "explicit-pairs.csv")
                     if (int(r["producer"]), int(r["consumer"])) == (p, c)]
            print(json.dumps({"edge_mask": mask, "records": links,
                              "disposition": "explicit" if links else ("review_queue" if mask else "absent")}))
            return
        args.out.mkdir(exist_ok=True, parents=True)
        source = (json.loads(args.reuse_source_census.read_bytes())["source_census"]
                  if args.reuse_source_census else authenticate_source())
        receipt = audit(db, args.out, source)
    (args.out / "graph-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in receipt.items() if k != "source_census"}))


if __name__ == "__main__":
    main()
