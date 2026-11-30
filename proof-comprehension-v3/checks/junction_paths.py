"""Trace named V3 supplier/consumer pairs on actual typed edges and recover their source headers.

python junction_paths.py analysis/results/rankings.sqlite --parts analysis/data
For an unpacked source tree, use --source-root path/to/src in place of --parts.
"""
import argparse
from array import array
from collections import defaultdict, deque
from contextlib import closing, ExitStack
import hashlib
import importlib.util
import json
from pathlib import Path
import sqlite3
from urllib.parse import quote

from verify_cones import incoming, RELEASE

# These groups follow the questions posed in the five reading chapters.
# Each pair is tested. The description is an editorial question, not a presumed proof edge.
PAIRS = [
    ("pole-to-window", 519480, 519471),
    ("window-criterion-to-fixed-target", 519471, 514708),
    ("field-kernel-to-supply", 514612, 514691),
    ("rescaling-to-supply", 514704, 514691),
    ("supply-to-top-specialization", 514691, 559316),
    ("joint-counts-to-row-window", 482679, 502037),
    ("descended-representation-to-galois-row", 531305, 533517),
    ("galois-row-to-every-character", 533517, 514633),
    ("countable-scalar-comparison-to-theta", 428803, 555482),
    ("theta-comparison-to-literature-assembly", 555482, 556496),
    ("siegel-weil-to-literature-assembly", 655523, 556496),
    ("eisenstein-continuation-to-literature-assembly", 685973, 556496),
    ("chow-height-to-covolume", 553980, 559312),
    ("small-sections-to-covolume", 554288, 559312),
    ("covolume-to-literature-assembly", 559312, 556496),
    ("finite-comparison-to-window-inequality", 552448, 552487),
    ("level-window-to-fixed-target", 933521, 514708),
    ("duality-to-arithmetic-window", 342370, 502037),
    ("tower-bound-to-arithmetic-window", 479514, 502037),
    ("all-characters-to-zeta-RH", 514633, 1022210),
    ("all-characters-to-zeta-zeros", 514633, 1022211),
    ("all-characters-to-right-half-plane", 514633, 1022212),
    ("all-characters-to-general-strip", 514633, 1022213),
    ("all-characters-to-primitive-strip", 514633, 1022214),
    ("check-whether-analytic-criterion-supplies-rescaling", 519471, 514704),
    ("check-whether-concrete-galois-row-supplies-conditional-rescaling", 533517, 514704),
]


def find_paths(consumer, suppliers, starts, premises):
    unseen = set(suppliers)
    parent = array("i", [-1]) * (len(starts)-1)
    parent[consumer] = consumer
    pending = deque([consumer])
    while pending and unseen:
        head = pending.popleft()
        for i in range(starts[head], starts[head+1]):
            other = premises[i]
            if parent[other] < 0:
                parent[other] = head
                pending.append(other)
                unseen.discard(other)
    paths = {}
    for supplier in suppliers:
        path = []
        if parent[supplier] >= 0:
            head = supplier
            path = [head]
            while head != consumer:
                head = parent[head]
                path.append(head)
        paths[supplier, consumer] = path
    return paths


def load_sources(paths, args):
    if args.source_root:
        return {file: (args.source_root / file).read_bytes() for file in paths}
    helper_path = args.archive_helper
    if helper_path is None:
        helper_path = args.parts.parent / "audit_source.py"
    spec = importlib.util.spec_from_file_location("archive_reader", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    sources = {}
    with ExitStack() as stack:
        parts, _ = helper.authenticated_parts(args.parts, stack)
        for path, raw in helper.regular_members(parts):
            file = path.removeprefix("lean/src/")
            if file in paths:
                sources[file] = raw
    if set(sources) != paths:
        raise ValueError(f"Missing source files: {paths-set(sources)}")
    return sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--source-root", type=Path)
    source.add_argument("--parts", type=Path)
    parser.add_argument("--archive-helper", type=Path)
    parser.add_argument("--out", type=Path, default=Path(__file__).with_name("junction-paths.json"))
    args = parser.parse_args()
    groups = defaultdict(set)
    for label, start, end in PAIRS:
        groups[end].add(start)
    with closing(sqlite3.connect(args.database.resolve().as_uri()+"?mode=ro", uri=True)) as db:
        size = db.execute("SELECT count(*) FROM nodes").fetchone()[0]
        starts, premises = incoming(db, size)
        paths = {}
        for consumer, suppliers in groups.items():
            paths.update(find_paths(consumer, suppliers, starts, premises))
        named = set().union(*({start,end} for _,start,end in PAIRS))
        ids = named.union(*(set(path) for path in paths.values()))
        nodes = {}
        for node in sorted(ids):
            record = db.execute("SELECT name,kind,file,line FROM nodes WHERE id=?", (node,)).fetchone()
            if record is None:
                raise ValueError(f"Missing endpoint or hop ID {node}")
            name, kind, file, line = record
            nodes[node] = {"name":name, "kind":kind, "file":file, "line":line}
        checked = []
        usage = {1:"type",2:"body",3:"both"}
        for label, start, end in PAIRS:
            path = paths[start,end]
            kinds = []
            for a,b in zip(path, path[1:]):
                kind = db.execute(
                    "SELECT kind_mask FROM edges WHERE prerequisite=? AND consumer=?", (a,b)).fetchone()
                if kind is None or kind[0] not in usage:
                    raise ValueError(f"Lost typed edge from {a} to {b}")
                kinds.append(usage[kind[0]])
            checked.append({"question":label, "supplier":start, "consumer":end,
                            "status":"reachable" if path else "no_directed_project_path",
                            "shortest_length":len(kinds) if path else None,
                            "node_ids_in_forward_order":path, "use_by_successive_edge":kinds})
    files = {row["file"] for row in nodes.values()}
    sources = load_sources(files,args)
    hashes = {f: hashlib.sha256(v).hexdigest() for f,v in sorted(sources.items())}
    for node, row in nodes.items():
        lines = sources[row["file"]].decode("utf-8").splitlines()
        at = row["line"]-1
        if not 0 <= at < len(lines):
            raise ValueError(f"Header outside source for {node}")
        leaf = row["name"].split(".")[-1]
        row["source_line"] = lines[at]
        row["leaf_on_source_line"] = leaf in lines[at]
        if node in named and not row["leaf_on_source_line"]:
            raise ValueError(f"Named junction symbol absent at recorded line: {node}")
        if node in named:
            excerpt = []
            for l in lines[at:at+16]:
                excerpt.append(l)
                if ":=" in l or l.rstrip().endswith(" where"):
                    break
            row["signature_excerpt"] = "\n".join(excerpt)
        row["source"] = (f"https://github.com/leanprover-community/riemann-hypothesis/blob/"
                         f"{RELEASE}/src/{quote(row['file'])}#L{row['line']}")
    total_steps = sum(len(row["use_by_successive_edge"]) for row in checked)
    report = {"release":RELEASE,
              "method":"Separate reverse breadth-first searches by consumer on the full typed project "
                       "edge relation, with supplier ID tie-breaking. Paths are then reported forward. "
                       "Every hop is looked up again by its two IDs. "
                       "Each named endpoint is matched to an original source header; included excerpts "
                       "are verbatim prefixes, not parsed or re-elaborated type signatures.",
              "source_check":"14 authenticated original archive parts" if args.parts else "provided source checkout",
              "scope_limit":"A path can pass through a structure or a statement type. Existence of a "
                            "path establishes reachability, not a direct body call, logical necessity, "
                            "proof of the English interpretation, or the sole possible proof.",
              "pairs_tested":len(checked),"pairs_reachable":sum(x["status"]=="reachable" for x in checked),
              "total_tested_hops_with_repetitions":total_steps,"distinct_path_or_endpoint_nodes":len(nodes),
              "named_source_headers_checked":len(named),"source_files_sha256":hashes,
              "checks":checked,"nodes":nodes}
    args.out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:report[k] for k in ["pairs_tested","pairs_reachable",
                     "total_tested_hops_with_repetitions","distinct_path_or_endpoint_nodes",
                     "named_source_headers_checked"]}))
    for row in checked:
        print(row["question"],row["shortest_length"],row["use_by_successive_edge"])


if __name__ == "__main__":
    main()
