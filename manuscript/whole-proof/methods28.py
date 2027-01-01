"""Independent finite checks for weighted support and peak live prerequisites."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path
import runpy


def sweep(groups, queries, weights, bucket):
    n = len(groups)
    tree = [[0, 0] for _ in range(n+1)]
    previous, answers = {}, {}

    def add(i, sign, w):
        while i <= n:
            tree[i][0] += sign
            tree[i][1] += sign*w
            i += i & -i

    def prefix(i, j):
        value = 0
        while i:
            value += tree[i][j]
            i -= i & -i
        return value

    if bucket:
        bins = defaultdict(list)
        for a, b in queries:
            bins[b].append((a, b))
        schedule = (q for b in range(n+1) for q in bins[b])
    else:
        schedule = sorted(queries, key=lambda q: q[1])
    pos = 0
    for a, b in schedule:
        while pos < b:
            pos += 1
            for key in groups[pos-1]:
                if key in previous:
                    add(previous[key], -1, weights[key])
                add(pos, 1, weights[key])
                previous[key] = pos
        answers[a, b] = tuple(prefix(b,j)-prefix(a,j) for j in range(2))
    return answers


def support():
    count = 0
    for n in range(5):
        queries = [(a,b) for b in reversed(range(n+1)) for a in range(b+1)]
        for g in product([(), (0,), (1,), (2,), (0,0), (0,1), (1,2,0)], repeat=n):
            for weights in [(1,2,3), (3,3,0), (1,-3,1)]:
                direct = {}
                for a,b in queries:
                    keys = {k for group in g[a:b] for k in group}
                    direct[a,b] = len(keys), sum(weights[k] for k in keys)
                assert direct == sweep(g,queries,weights,True) == sweep(g,queries,weights,False)
                count += len(direct)
    assert sweep([(0,1)],[(0,1)],(3,3),True)[0,1] == (2,6)
    print(count, "distinct-support ranges, two schedules")


def profiles(vertices, arcs):
    for order in permutations(vertices):
        pos = {v:i for i,v in enumerate(order)}
        if any(pos[u] >= pos[v] for u,v in arcs):
            continue
        end = {u:max([pos[u]]+[pos[v] for a,v in arcs if u==a]) for u in order}
        gaps = [sum(pos[u] <= i < end[u] for u in order) for i in range(len(order)-1)]
        yield order, max(gaps, default=0), tuple(gaps)


def one_shot(vertices, arcs):
    # Search raw BP1–5 states. Premature removal is allowed and can lead to a dead end.
    pred = {v:frozenset(u for u,w in arcs if w==v) for v in vertices}
    @lru_cache(None)
    def play(seen, live):
        if seen == vertices:
            return len(live)
        scores = [play(seen,live-{v}) for v in live]
        scores.extend(play(seen|{v},live|{v}) for v in vertices-seen if pred[v] <= live)
        return max(len(live),min(scores,default=len(vertices)+1))
    return play(frozenset(),frozenset())


def peak():
    graphs = orders = 0
    for n in range(1,6):
        vertices = frozenset(range(n))
        pairs = list(combinations(sorted(vertices),2))
        for mask in range(1<<len(pairs)):
            arcs = [e for i,e in enumerate(pairs) if mask>>i & 1]
            options = list(profiles(vertices,arcs))
            assert min(row[1] for row in options)+1 == one_shot(vertices,arcs)
            graphs += 1
            orders += len(options)
    assert graphs == 1099
    arcs = [(0,1),(2,3)]
    sample = {o:g for o,p,g in profiles(range(7),arcs)}
    slow,fast = sample[0,4,5,6,1,2,3], sample[0,2,1,3,4,5,6]
    assert max(slow) < max(fast) and sum(slow) > sum(fast)
    reversal = slow,fast
    print(graphs, "DAGs,", orders, "orders, peak vs mean reversal", reversal)
    project = Path(__file__).resolve().parents[2]/"analysis/strategy_comparison/compare_example_orders.py"
    plans = runpy.run_path(str(project))["plan_orders"]
    for u,v in product([("A","B"), ("D",)], [("B","C"), ("E",)]):
        arcs = [(p,"U") for p in u]+[(p,"V") for p in v]+[(p,"T") for p in "UVC"]
        nodes = frozenset(a for e in arcs for a in e)
        independent = {"".join(o):p for o,p,_ in profiles(nodes,arcs)}
        rows = plans(u,v)
        assert len(rows)==len(independent) and {r[4]:r[2] for r in rows}==independent
        assert 1+min(independent.values())==one_shot(nodes,arcs)
        print("".join(u), "".join(v),len(rows),min(independent.values()),max(independent.values()))


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    support()
    peak()
