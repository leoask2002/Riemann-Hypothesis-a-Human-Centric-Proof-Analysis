"""Display a shortest kernel reference path to one of the five exports."""
import argparse
from pathlib import Path

import duckdb

VIA = ((1, "type"), (2, "value"), (4, "literal"), (8, "quotient"), (16, "block"))


def query(out, node, bit):
    db = duckdb.connect()
    db.read_parquet(str(out / "paths.parquet")).create_view("paths")
    db.read_parquet(str(out / "constants.parquet")).create_view("k")
    cols = f"depth_{bit}, consumer_{bit}, via_{bit}"
    q = db.execute
    if node.startswith("d:"):
        db.read_parquet(str(out / "declarations.parquet")).create_view("d")
        data = q("select main_id,comparison from d where declaration_id=?", [int(node[2:])]).fetchall()
        if not data or data[0][0] is None:
            raise SystemExit("No unique matched main constant. Inspect declarations.parquet.")
        node = data[0][0]
    else:
        node = int(node)
    while True:
        [(name, origin, file, start, end, depth, nxt, mask)] = q(f"""
            select name,origin,file,start_line,end_line,{cols} from k join paths using(id)
            where id=?""", [node]).fetchall()
        if depth < 0:
            print(f"{node} {name} is outside root {bit}")
            break
        location = f"{file}:{start}-{end}" if file else origin
        rel = "+".join(label for flag,label in VIA if mask & flag)
        print(f"{depth:2d}  {node} {name}  {location}  {rel}")
        if depth == 0:
            break
        node = nxt


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("results", type=Path)
    p.add_argument("node", help="kernel ID or d: followed by a backwards-audit ID")
    p.add_argument("root", type=int, choices=(1,2,4,8,16))
    a = p.parse_args()
    query(a.results, a.node, a.root)
