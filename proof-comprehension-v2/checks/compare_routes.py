"""Enumerate teaching orders for the contracted, eight-unit forward reconstruction."""
from itertools import permutations
import json

# Inputs that the learner must already have explained for this exercise.
NEEDS = {"R": "", "T": "", "W": "R", "F": "RT", "B": "FW",
         "P": "", "H": "BP", "D": "H"}
SUBJECT = dict(R="arithmetic", W="arithmetic", T="geometry", F="geometry",
               B="comparison", P="analysis", H="analysis", D="analysis")


def measures(order):
    seen = set()
    peak = 0
    for i, unit in enumerate(order):
        if not set(NEEDS[unit]) <= seen:
            return None
        seen.add(unit)
        still_needed = {p for s in order[i+1:] for p in NEEDS[s]}
        peak = max(peak, len(seen & still_needed))
    switches = sum(SUBJECT[x] != SUBJECT[y] for x, y in zip(order, order[1:]))
    return peak, switches, order.index("P")+1


def main():
    groups = {}
    for order in permutations(NEEDS):
        v = measures(order)
        if v is not None:
            groups.setdefault(v, []).append("".join(order))
    frontier = []
    for v, examples in sorted(groups.items()):
        dominated = any(u != v and all(a <= b for a, b in zip(u, v)) for u in groups)
        if not dominated:
            frontier.append({"peak":v[0], "switches":v[1], "criterion_position":v[2],
                             "orders":len(examples), "example":min(examples)})
    output = {"units":NEEDS, "context":SUBJECT, "feasible_orders":sum(map(len, groups.values())),
              "frontier":frontier}
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
