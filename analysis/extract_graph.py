"""Project the Proofs & Reasons full compiled declaration graph into two TSVs.

Run: python analysis/extract_graph.py analysis/data/alp-declaration-graph.json.gz
The original dataset is one JSON object with metadata and one node per line.
Only the Python standard library is required.
"""

import argparse
import csv
import gzip
import hashlib
import json
import tempfile
from collections import Counter
from pathlib import Path


SOURCE_HASH = "9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc"
GRAPH_URL = "https://photos.proofsandreasons.io/alp-graph/alp-declaration-graph.json.gz"
METHOD_URL = "https://proofsandreasons.io/rh-graph.html"


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read_header(stream):
    # The publisher places meta and nodes on separate header lines.
    first_line = stream.readline().strip()
    if not first_line.endswith(","):
        raise ValueError("Unexpected graph metadata header")
    meta = json.loads(first_line[:-1] + "}")["meta"]
    if stream.readline().strip().replace(" ", "") != '"nodes":[':
        raise ValueError("Expected the nodes array")
    return meta


def node_records(stream):
    for line in stream:
        record = line.strip()
        if record in {"]", "]}"}:
            if record == "]" and stream.readline().strip() != "}":
                raise ValueError("Expected closing object")
            if stream.read().strip():
                raise ValueError("Trailing content after nodes array")
            return
        if record:
            yield json.loads(record.removesuffix(","))
    raise ValueError("Truncated nodes array")


def extract(input_path, outdir):
    input_path = input_path.resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=outdir) as temp:
        stage = Path(temp)
        with (gzip.open(input_path, "rt", encoding="utf-8") as stream,
              (stage / "nodes.tsv").open("w", encoding="utf-8", newline="") as node_file,
              (stage / "edges.tsv").open("w", encoding="utf-8", newline="") as edge_file):
            meta = read_header(stream)
            if meta["source_sha256"] != SOURCE_HASH:
                raise ValueError("Dataset describes a different source release")
            expected_nodes = meta["declarations"]
            roles = bytearray(expected_nodes)
            names = Counter()
            kinds = Counter()
            modules = set()
            counts = Counter()
            examples = {}
            nodes = csv.writer(node_file, delimiter="\t", lineterminator="\n")
            nodes.writerow(["id", "name", "file", "line", "kind", "rh_distance"])
            edge_file.write("prerequisite_id\tconsumer_id\tkind\n")
            for i, node in enumerate(node_records(stream)):
                if node["id"] != i or i >= expected_nodes:
                    raise ValueError(f"Unexpected id at row {i}")
                name = node["name"]
                file = node["file"]
                kind = node["kind"]
                distance = node["steps_below_riemannHypothesis"]
                nodes.writerow([i, name, file, node["line"], kind, distance])
                names[name] += 1
                kinds[kind] += 1
                modules.add(file)
                if name in {"riemannHypothesis", "riemannZeta_eq_zero_re",
                            "LFunction_ne_zero_of_half_lt_re", "LFunction_eq_zero_re",
                            "LFunction_eq_zero_re_of_isPrimitive"}:
                    examples.setdefault(name, []).append([i, file, node["line"]])
                counts["nodes"] += 1
                counts["rh_reachable"] += distance is not None
                signature = set(node["uses_in_signature"])
                body = set(node["uses_in_body"])
                if len(signature) != len(node["uses_in_signature"]) or len(body) != len(node["uses_in_body"]):
                    raise ValueError(f"Repeated edge within one category at row {i}")
                dependencies = signature | body
                counts["distinct_directed_pairs"] += len(dependencies)
                counts["both_type_and_value"] += len(signature & body)
                counts["self_pairs"] += i in dependencies
                for prerequisite in dependencies:
                    if not isinstance(prerequisite, int) or not 0 <= prerequisite < expected_nodes:
                        raise ValueError(f"Out-of-range reference {prerequisite} at row {i}")
                    roles[prerequisite] |= 1
                if dependencies:
                    roles[i] |= 2
                for key, label in (("uses_in_signature", "type"), ("uses_in_body", "value")):
                    counts[label] += len(node[key])
                    edge_file.writelines(f"{p}\t{i}\t{label}\n" for p in node[key])

        counts["typed_edges"] = counts["type"] + counts["value"]
        counts["no_consumers_or_prerequisites"] = roles.count(0)
        counts["no_prerequisites"] = roles.count(0) + roles.count(1)
        counts["no_consumers"] = roles.count(0) + roles.count(2)
        counts["names_shared_by_multiple_ids"] = sum(n > 1 for n in names.values())
        counts["distinct_display_names"] = len(names)
        counts["rows_with_repeated_display_names"] = sum(n for n in names.values() if n > 1)
        counts["files_with_at_least_one_node"] = len(modules)
        if counts["nodes"] != expected_nodes:
            raise ValueError(f"Expected {expected_nodes} nodes, extracted {counts['nodes']}")
        if meta["links"] not in (counts["distinct_directed_pairs"], counts["typed_edges"]):
            raise ValueError(f"Published link count disagrees with extracted counts: {counts}")
        if counts["typed_edges"] != counts["distinct_directed_pairs"] + counts["both_type_and_value"]:
            raise ValueError("Typed and distinct pair counts disagree")
        if not any(i[1] == "Main.lean" for i in examples.get("riemannHypothesis", [])):
            raise ValueError("The expected theorem in Main.lean is missing")
        # Prefix-stripped Lean names need not be unique. Preserve all offending
        # rows and their original IDs so consumers can resolve them by location.
        with ((stage / "nodes.tsv").open(encoding="utf-8", newline="") as inventory,
              (stage / "repeated_names.tsv").open("w", encoding="utf-8", newline="") as repeated):
            reader = csv.DictReader(inventory, delimiter="\t")
            writer = csv.writer(repeated, delimiter="\t", lineterminator="\n")
            writer.writerow(["name", "id", "file", "line", "kind"])
            for row in reader:
                if names[row["name"]] > 1:
                    writer.writerow([row["name"], row["id"], row["file"], row["line"], row["kind"]])
        outputs = ["nodes.tsv", "edges.tsv", "repeated_names.tsv"]
        text = {
            "dataset_url": GRAPH_URL, "method": METHOD_URL,
            "input_filename": input_path.name, "input_bytes": input_path.stat().st_size,
            "input_sha256": sha256(input_path), "publisher_metadata": meta,
            "edge_orientation": "prerequisite -> consumer",
            "identity": "dataset id; private prefixes were removed by the publisher from display names",
            "derived_counts": dict(sorted(counts.items())),
            "source_kinds": dict(kinds.most_common()), "headline_rows": examples,
            "outputs": {n: {"bytes": (stage / n).stat().st_size, "sha256": sha256(stage / n)}
                        for n in outputs},
        }
        with (stage / "graph_provenance.json").open("w", encoding="utf-8") as outfile:
            json.dump(text, outfile, ensure_ascii=False, indent=2)
            outfile.write("\n")
        for name in [*outputs, "graph_provenance.json"]:
            (stage / name).replace(outdir / name)
        print(json.dumps(text["derived_counts"], indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Full compiled declaration graph .json.gz")
    parser.add_argument("--out", type=Path, default=Path(__file__).parent / "data")
    args = parser.parse_args()
    extract(args.input, args.out)
