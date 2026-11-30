"""Exact comparison of four invented proof-reading plans. Python 3, standard library."""
from itertools import permutations, product

COST = {"A": 4, "B": 3, "C": 4, "D": 3, "E": 2, "U": 2, "V": 2, "T": 2}
CONTEXT = {"A": "x", "B": "x", "C": "y", "D": "z",
           "E": "z", "U": "x", "V": "y", "T": "y"}


def plan_orders(u_inputs, v_inputs):
    dependencies = {"U": u_inputs, "V": v_inputs, "T": ("U", "V", "C")}
    units = sorted(set(dependencies).union(*dependencies.values()))
    cost = sum(COST[unit] for unit in units)
    two_input_u = len(u_inputs) == 2
    two_input_v = len(v_inputs) == 2
    uses_shared_b = "B" in u_inputs and "B" in v_inputs
    questions = 1 + int(two_input_u) + int(two_input_v) + int(uses_shared_b)
    rows = []
    for order in permutations(units):
        at = {unit: index for index, unit in enumerate(order)}
        if any(at[p] >= at[q] for q, inputs in dependencies.items() for p in inputs):
            continue
        loads = []
        for cut in range(1, len(order) + 1):
            live = {p for q, inputs in dependencies.items() if at[q] >= cut
                    for p in inputs if at[p] < cut}
            loads.append(len(live))
        switches = sum(CONTEXT[a] != CONTEXT[b] for a, b in zip(order, order[1:]))
        rows.append((cost, -questions, max(loads), switches, "".join(order)))
    return rows


def dominates(left, right):
    return all(a <= b for a, b in zip(left, right)) and left != right


def main():
    groups = []
    for u, v in product([("A", "B"), ("D",)], [("B", "C"), ("E",)]):
        rows = plan_orders(u, v)
        groups.append(("".join(u) + "/" + "".join(v), rows))
    metrics = {item[:4] for _, rows in groups for item in rows}
    front = {m for m in metrics if not any(dominates(n, m) for n in metrics)}
    print("U/V  feasible orders  cost  question opportunities  peak range  switches range")
    for label, rows in groups:
        print(label, len(rows), rows[0][0], -rows[0][1],
              (min(x[2] for x in rows), max(x[2] for x in rows)),
              (min(x[3] for x in rows), max(x[3] for x in rows)))
    print("Nondominated tuples and lexicographically first witness within each plan")
    for m in sorted(front):
        for label, rows in groups:
            witnesses = [row[4] for row in rows if row[:4] == m]
            if witnesses:
                print(label, (m[0], -m[1], m[2], m[3]), min(witnesses),
                      "tied orders", len(witnesses))


if __name__ == "__main__":
    main()
