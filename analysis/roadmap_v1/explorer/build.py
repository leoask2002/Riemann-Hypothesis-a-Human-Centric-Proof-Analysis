"""Build the self-contained roadmap explorer from the joined, pinned project data."""
import csv
import json
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANALYSIS = HERE.parents[1]
sys.path.insert(0, str(ANALYSIS))
from fields import MSC, classify_detail


def records(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def document(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    census = document(ANALYSIS / "clustering/consensus/integrated.json")
    witnesses = document(ANALYSIS / "pillars/witness_paths.json")
    clusters = {row["id"]: row for row in records(ANALYSIS / "clustering/consensus/source-verified-landmarks.csv")}
    anchors = {row["id"]: row for row in records(ANALYSIS / "pillars/source_anchors.csv")}
    database = ANALYSIS / "results/rankings.sqlite"
    con = sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)
    roles = {1: "type", 2: "body", 3: "both"}
    names = {}
    nodes = {}
    for key, node in witnesses["nodes"].items():
        anchor = anchors[key]
        assert anchor["short_name_on_line"] == "True" and node["name"] == anchor["name"]
        assert node["file"] == anchor["file"] and node["line"] == int(anchor["published_line"])
        field = classify_detail("lean/src/" + node["file"])
        more = clusters.get(key)
        assert (more is None) == (node["kind"] == "structure")
        nodes[key] = dict(name=node["name"], file=node["file"], line=node["line"], kind=node["kind"],
                          fields=field.fields, rule=field.rule, evidence=field.evidence,
                          context=int(more["context_cluster"]) if more else None,
                          ward=int(more["ward_cluster"]) if more else None,
                          community=int(more["graph_community"]) if more else None,
                          pbs=".".join(more["transitive125"]) if more else None)
        names[node["name"]] = int(key)
    seen = set()
    for path in witnesses["paths"]:
        edges = path["edges"]
        if path["distance"] == -1:
            assert not edges
            continue
        assert len(edges) == path["distance"] and edges
        assert edges[0][0] == names[path["pillar"]] and edges[-1][1] == names[path["target"]]
        assert all(a[1] == b[0] for a, b in zip(edges, edges[1:]))
        for a, b, mask in edges:
            if (a, b) not in seen:
                row = con.execute("SELECT * FROM edges WHERE prerequisite=? AND consumer=?", (a, b)).fetchone()
                assert row == (a, b, mask) and mask in roles
                seen.add((a, b))
    con.close()
    field_rows = records(ANALYSIS / "fields_output/field-summary.csv")
    field_data = {}
    for row in field_rows:
        field_data.setdefault(row["population"], {})[row["field"]] = float(row["node_mass"])
    denominators = document(ANALYSIS / "fields_output/flow-summary.json")["node_denominators"]
    assert all(sum(table.values()) == denominators[scope] for scope, table in field_data.items())
    for flow in census["flow"].values():
        assert sum(sum(row) for row in flow["matrix"]) == flow["pairs"]
        assert sum(value > 0 for row in flow["matrix"] for value in row) == len(flow["witnesses"])
    data = dict(nodes=nodes, paths=witnesses["paths"], anchors=census["anchors"], groups=census["groups"],
                flow=census["flow"], fields=field_data, denominators=denominators, msc=MSC)
    packed = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = (HERE / "template.html").read_text(encoding="utf-8").replace("__ROADMAP_DATA__", packed)
    assert len(html.encode("utf-8")) < 200 * 1024
    (HERE / "proof-roadmap.html").write_text(html, encoding="utf-8", newline="\n")
    print(f"{len(nodes)} anchors, {len(seen)} distinct route edges, {len(html.encode('utf-8'))} HTML bytes")


if __name__ == "__main__":
    main()
