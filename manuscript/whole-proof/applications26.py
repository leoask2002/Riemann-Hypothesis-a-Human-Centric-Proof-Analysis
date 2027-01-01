"""Independent small examples for the four project-method comparisons."""
from itertools import combinations, permutations, product
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
project = runpy.run_path(str(HERE.parents[1] / "analysis/strategy_comparison/compare_example_orders.py"))
v = set(range(4))

def neighbors(edges, group):
    return {b for a,b in edges if a in group}

def shells(edges, start):
    front = seen = {start}
    for _ in range(3):
        front = neighbors(edges, front) - seen
        seen = seen | front
        yield len(front)

def reach(edges, start, missing=None):
    seen = set()
    front = {start}
    while front:
        seen |= front
        front = neighbors(edges, front) - seen - {missing}
    return seen

def common(edges):
    return {(i,j) for i,j in combinations(sorted(v),2) if neighbors(edges,{i}) & neighbors(edges,{j})}

def separation(edges, prefix):
    return len(neighbors(edges, prefix) - prefix)

def peak(edges, order):
    return max(separation(edges, set(order[:i])) for i in range(1,len(order)+1))

def run():
    path = {(0,1),(1,2),(2,3)}
    sh = list(zip(*(shells(path, i) for i in sorted(v))))
    assert sh == [(1,1,1,0),(1,1,0,0),(1,0,0,0)]
    assert [tuple(map(sum, zip(*sh[:k]))) for k in (1,2,3)] == [(1,1,1,0),(2,2,1,0),(3,2,1,0)]
    # Compare all 4096 loop-free directed graphs on four objects, two roots.
    choices = list(permutations(sorted(v),2))
    for mask in range(1 << len(choices)):
        e = {p for i,p in enumerate(choices) if (mask >> i) & 1}
        trimmed = {(a,b) for a,b in e if b not in (0,1)}
        for missing in [None,*sorted(v)]:
            f = {(-1,0),(-1,1)}
            assert reach(e|f,-1,missing) == reach(trimmed|f,-1,missing)
        for i in v:
            assert sum(shells(e,i)) == len(reach(e,i))-1
    e = {(0,1),(2,1),(2,0),(3,0)}
    assert common(e) == {(0,2),(2,3)}
    assert common({(b,a) for a,b in e}) == {(0,1)}
    # Edge (user, prerequisite), backwards order in the separation definition.
    e = {(1,0)}
    assert peak(e,(1,0)) == 1 and peak(e,(0,1)) == 0
    count = cuts = 0
    for u,w in product([("A","B"),("D",)], [("B","C"),("E",)]):
        e = {(a,b) for a,ps in {"U":u, "V":w, "T":("U","V","C")}.items() for b in ps}
        rows = project["plan_orders"](u,w)
        valid = [seq for seq in permutations(sorted({i for edge in e for i in edge}))
                 if all(seq.index(b)<seq.index(a) for a,b in e)]
        assert sorted("".join(s) for s in valid) == sorted(r[-1] for r in rows)
        for _,_,load,_,order in rows:
            assert peak(e,order[::-1]) == load
            for j in range(len(order)+1):
                live = {b for a,b in e if order.index(b)<j<=order.index(a)}
                assert len(live) == separation(e,set(order[j:]))
                cuts += 1
            count += 1
    print("4096 directed graphs, two projections,",count,"topological presentations,",cuts,"cuts")

if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run()
