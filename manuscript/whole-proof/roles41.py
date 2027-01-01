"""Check all omitted pairs and the further pairs with both immediate inputs read.

Usage: python -B roles41.py OUT [--graph W]
W is the Review 38 directory containing dag38.csv, also accepted as a file.
The manual files and inputs40.csv are read relative to this script. Each role
is local to one (meeting, input) edge. Counts refer to the input-pair inventory,
not to distinct proofs, independent arguments, or historical matches.
"""
import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
RECEIPTS = HERE / "receipts"
TABLES = {"arithmetic41": 8, "chain41": 56, "volume41": 55, "projection41": 53}
ROLES = {"type", "relay", "projection", "apply", "bundle", "definition", "unused"}
KEY = ["meeting", "input1", "input2"]
READING = ["role1", "role2", "interaction", "limit"]
INVENTORY = KEY + "direct indirect chosen short path_pairs user name1 name2".split()
LINK = re.compile(r"https://github\.com/leanprover-community/riemann-hypothesis/"
                  r"blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/[^#\s]+"
                  r"#L([1-9][0-9]*)-L([1-9][0-9]*)")


def require(condition, error):
    if not condition:
        raise ValueError(error)


def read(path, header=None):
    with path.open(newline="", encoding="utf-8") as stream:
        rows = csv.DictReader(stream)
        if header is not None:
            require(rows.fieldnames == header, f"Unexpected columns in {path}")
        return list(rows)


def graph_path(out, graph):
    if graph is not None:
        return graph / "dag38.csv" if graph.is_dir() else graph
    for directory in (out, Path.cwd(), out.parent / "RH-evidence38"):
        candidate = directory / "dag38.csv"
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("Supply --graph W pointing to the Review 38 directory or dag38.csv")


def load_graph(path):
    pins = [r for r in read(RECEIPTS / "index38.csv") if r["file"] == "dag38.csv"]
    require(len(pins) == 1 and sha256(path.read_bytes()).hexdigest() == pins[0]["sha256"],
            f"Graph hash differs from receipts/index38.csv for {path}")
    graph = {r["node"]: r for r in read(path)}
    require(len(graph) == int(pins[0]["rows"]) == 1441, "Graph row count changed")
    return graph


def key(row):
    return tuple(row[k] for k in KEY)


def readings(expected):
    by_key, edges = {}, {}
    for table, count in TABLES.items():
        name = table + ".csv"
        rows = read(HERE / name, KEY + READING)
        require(len(rows) == count, f"Wrong row count in {name}")
        ordered = []
        for line, row in enumerate(rows, 2):
            location = f"{name}#L{line}"
            k = key(row)
            require(None not in row and all(x and x.strip() for x in row.values()),
                    f"Missing or extra field at {location}")
            require(k not in by_key, f"Duplicate pair {k} at {location}")
            for i in (1, 2):
                edge = (k[0], k[i])
                role = row[f"role{i}"]
                require(role in ROLES, f"Unknown role {role} at {location}")
                require(edges.setdefault(edge, role) == role,
                        f"Conflicting role for {edge} at {location}, previously {edges[edge]}")
            by_key[k] = dict(row, reading=location)
            ordered.append(k)
        group = set(ordered)
        require(ordered == [k for k in expected if k in group], f"Inventory order differs in {name}")
    require(set(by_key) == set(expected), "Unchosen and reviewed pair sets differ")
    return by_key, edges


def run(out, graph=None):
    nodes = load_graph(graph_path(out, graph))
    source = RECEIPTS / "inputs40.csv"
    inventory = read(source, INVENTORY)
    require(len(set(map(key, inventory))) == len(inventory) == 330, "Invalid inputs40 population")
    omitted = {key(r): (line, r) for line, r in enumerate(inventory, 2) if r["chosen"] == "0"}
    require(len(omitted) == 172, "Expected 172 unchosen input pairs")
    notes, edges = readings(omitted)
    shared = read(HERE / "shared41.csv", KEY + READING)
    extra = [key(r) for r in inventory if r["chosen"]!="0" and
             all((r["meeting"],r[f"input{i}"]) in edges for i in (1,2))]
    require(len(extra)==36 and list(map(key,shared))==extra, "Additional pair inventory changed")
    for line,r in enumerate(shared,2):
        c,i,j=key(r)
        require(None not in r and all(r.values()) and
                (r["role1"],r["role2"])==(edges[c,i],edges[c,j]), f"shared41 line {line}")
        notes[c,i,j]=dict(r,reading=f"shared41.csv#L{line}")
    window = read(HERE / "window41.csv", KEY + READING)
    high = [key(r) for r in inventory if r["meeting"] in ("1388518","1484701","1380729")]
    require(len(high)==17 and list(map(key,window))==high, "Window selection changed")
    for line,r in enumerate(window,2):
        c,i,j=key(r)
        require(key(r) not in notes and None not in r and all(r.values()), f"window41 line {line}")
        for k,node in enumerate((i,j),1):
            role=r[f"role{k}"]
            require(role in ROLES and edges.setdefault((c,node),role)==role, "Window edge role mismatch")
        notes[c,i,j]=dict(r,reading=f"window41.csv#L{line}")
    report, further, remaining = [], [], []
    for line, r in enumerate(inventory, 2):
        c,i,j = key(r)
        require(int(i) < int(j) and {i, j} <= set(nodes[c]["inputs"].split()),
                f"Invalid graph edges at inputs40 line {line}")
        direct, indirect, short, paths = (int(r[f]) for f in ("direct", "indirect", "short", "path_pairs"))
        require(min(direct, indirect, short) >= 0 and 0 < direct + indirect <= paths
                and short <= direct + indirect, f"Bad counts at inputs40 line {line}")
        for node, field in ((c, "user"), (i, "name1"), (j, "name2")):
            d = nodes[node]
            match = LINK.fullmatch(d["url"])
            require(d["name"] == r[field] and d["mask"] == "31" and match
                    and int(match[1]) <= int(match[2]), f"Invalid graph metadata at node {node}")
        ids=dict(inventory=f"receipts/inputs40.csv#L{line}",mask=nodes[c]["mask"],caller=nodes[c]["url"],
                 target1=nodes[i]["url"],target2=nodes[j]["url"])
        if key(r) in notes:
            target=report if key(r) in omitted else further
            target.append(dict(r, **notes[c,i,j], **ids))
        else:
            remaining.append(dict(r,role1=edges.get((c,i),"pending"),role2=edges.get((c,j),"pending"),**ids))

    meetings = {c for c, _ in edges}
    roles = defaultdict(set)
    for (_, node), role in edges.items():
        roles[node].add(role)
    counts = Counter(edges.values())
    require((len(meetings), len(edges), len(roles)) == (23, 123, 89), "Edge population changed")
    totals = [sum(int(r[f]) for r in report) for f in ("direct", "indirect", "short", "path_pairs")]
    require(totals == [102, 445, 167, 15981], "Input multiplicities changed")
    out.mkdir(parents=True, exist_ok=True)
    fields = INVENTORY + READING + "inventory reading mask caller target1 target2".split()
    with (out / "roles41.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(report)
    require(Counter((r['role1'],r['role2']).count('pending') for r in remaining)=={1:45,2:60},
            "Pending edge distribution changed")
    all_edges={(r['meeting'],r[k]) for r in inventory for k in ('input1','input2')}
    require(len(all_edges)==235 and len(all_edges-set(edges))==112, "Unexpected number of edges")
    for name,rows in (('further41',further),('pending41',remaining)):
        with (out/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    print("Additional readings, remaining pairs and remaining edges",len(further),len(remaining),
          len(all_edges-set(edges)))
    print("Total and remaining path multiplicities",*[sum(int(r['path_pairs']) for r in rows)
                                                      for rows in (inventory,remaining)])
    print(len(report)+len(further), "of", len(inventory), "input pairs,", len(meetings), "meetings,",
          len(edges), "edges,", len(roles), "distinct inputs")
    print("Roles by edge", sorted(counts.items()))
    print("Inputs with different roles across meetings", sum(len(x) > 1 for x in roles.values()))
    print("Omitted pairs only. Sums of direct, indirect, short and path_pairs", totals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--graph", type=Path)
    args = parser.parse_args()
    run(args.out, args.graph)
