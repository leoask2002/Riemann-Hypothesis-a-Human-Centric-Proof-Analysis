"""Enumerate distinct-address assignments on each conflict component.

Usage: python -B antecedents-eighteen.py [path/to/manuscript/whole-proof]
The companion CSV is read next to this script. No files are written.
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path
import sys


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def components(options):
    by_address = defaultdict(set)
    for method, choices in options.items():
        for url, _ in choices:
            by_address[url].add(method)
    unseen = set(options)
    while unseen:
        here = {min(unseen)}
        pending = list(here)
        while pending:
            for url, _ in options[pending.pop()]:
                extra = by_address[url] - here
                here.update(extra)
                pending.extend(extra)
        unseen -= here
        yield here


def spectrum(options, group):
    # Every assignment must cover the whole group. Branch on the most
    # constrained remaining row. No value pruning or frontier truncation.
    scores = Counter()

    def visit(todo, occupied, graded, whole):
        if not todo:
            scores[graded, whole] += 1
            return
        def priority(row):
            return sum(url not in occupied for url, _ in options[row]), row
        row = min(todo, key=priority)
        for url, grade in options[row]:
            if url not in occupied:
                visit(todo - {row}, occupied | {url}, graded + bool(grade), whole + (grade == "W"))
    visit(group, set(), 0, 0)
    return scores


def all_plans(options):
    total = Counter({(0, 0): 1})
    for group in components(options):
        further = Counter()
        for (g, w), n in spectrum(options, group).items():
            for (a, b), m in total.items():
                further[g + a, w + b] += n * m
        total = further
    front = {}
    high = -1
    for g, w in sorted(total, reverse=True):
        if w > high:
            high = w
            front[g, w] = total[g, w]
    return sum(total.values()), front


def check(base):
    methods = defaultdict(list)
    for r in read(base / "receipts/wider-addresses.csv"):
        methods[r["id"]].append((r["url"], r["chosen_grade"]))
    assert len(methods) == 197 and all(len(v) == 2 for v in methods.values())
    for name in ("additional-uses", "wider-sixteen-uses"):
        for r in read(base / (name + ".csv")):
            if r["id"] in methods:
                methods[r["id"]].append((r["application"], r["assessment"]))
    assert {k for k in methods if len(methods[k]) > 2} == {"V08", "V09", "S05", "S06"}
    before = all_plans(methods)
    assert before[1] == {(174, 87): 128, (173, 88): 128}
    placements = read(Path(__file__).with_name("antecedents-eighteen-uses.csv"))
    additions = [r for r in placements if r["id"] in methods]
    assert {r["id"] for r in additions} == {"D06", "D08", "D10", "D50"}
    for r in additions:
        assert not any(u == r["application"] for choices in methods.values() for u, g in choices)
        methods[r["id"]].append((r["application"], r["assessment"]))
    after = all_plans(methods)
    assert after[1] == {(178, 89): 128, (177, 90): 128}
    print("197 rows, full assignments, (graded, whole) -> assignments")
    print("Review 16", *before)
    print("With four applications", *after)


def controls():
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import product
    # A16. At level one there is only the principal character. The
    # exceptional assignment is needed exactly on that admitted pair.
    omitted = []
    for mod_one, principal, point_one in product((False, True), repeat=3):
        if (mod_one and not principal) or not (mod_one or not principal):
            continue
        guarded = not principal or not point_one
        if not guarded:
            omitted.append((mod_one, principal, point_one))
        assert guarded or (mod_one and point_one)
    assert omitted == [(True, True, True)]
    # D10. One uniform iteration on A -> B,C and B -> C.
    def step(outgoing):
        d = Q(17, 20)
        n = len(outgoing)
        base = (1 - d + d * Q(outgoing.count(()), n)) / n
        return [base + sum(d * row.count(i) / (n * len(row))
                           for row in outgoing if row) for i in range(n)]
    assert step([(1, 2), (2,), ()]) == [Q(13, 90), Q(103, 360), Q(41, 72)]
    assert step([(1, 1, 2), (2,), ()])[1] - step([(1, 2), (2,), ()])[1] == Q(17, 360)
    # D50. Independent interval recurrence for the NLTK example grammar,
    # with lexical and unary terminal expansions folded into the base cases.
    words = "I saw John with a dog with my cookie".split()

    @lru_cache(None)
    def count(symbol, left, right):
        part = words[left:right]
        if symbol == "PP":
            return count("NP", left + 1, right) if len(part) > 1 and part[0] == "with" else 0
        if symbol == "VP":
            base = int(part == ["saw"])
            if len(part) > 1 and part[0] == "saw":
                base += count("NP", left + 1, right)
        else:
            base = int(part in (["I"], ["John"], ["a", "dog"], ["my", "cookie"]))
        return base + sum(count(symbol, left, k) * count("PP", k, right)
                          for k in range(left + 1, right))
    assert sum(count("NP", 0, k) * count("VP", k, len(words))
               for k in range(1, len(words))) == 5


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    controls()
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent)
