"""Replay the original historical series and add separate Review 26 columns.

W means comparable at the recorded scope. Positions are local to a row.
The wider allocation test alone imposes distinct literal URLs across rows.
"""
from collections import Counter, defaultdict
import csv
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.optimize import linear_sum_assignment

HERE = Path(__file__).resolve().parent
R = HERE / "receipts"
ENUM = runpy.run_path(str(HERE / "antecedents-eighteen.py"))
read = ENUM["read"]
DISPUTED = "https://arxiv.org/abs/1512.03144"


def uses(name):
    return read(HERE / (name + "-uses.csv"))


def save(path, rows):
    with path.open("w", newline="") as f:
        out = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def baseline(rows):
    # Build Edition 16 in temporary storage. Match every existing row by ID.
    with TemporaryDirectory() as temp:
        p = Path(temp)
        runpy.run_path(str(HERE / "history.py"))["main"](p)
        original = {r["id"]: r for r in read(p / "history.csv")}
        passages = read(p / "history-passages.csv")
    assert len(rows) == len(original) == len({r["id"] for r in rows}) == 297
    for r in rows:
        v = original[r["id"]]
        for old, now in zip(("population", "title", "local_status", "best_2019", "fixed_all", "with_G16_G35"),
                            ("population", "title", "local", "fixed_2019", "fixed_all", "G16_G35")):
            assert v[old] == r[now]
        if r["population"] == "wider":
            assert r["supplemental_or_provisional"] == v["wider_candidate"]
        if r["population"] != "forwarding":
            assert r["independence"] == "unverified"
    extras = {k: r['catalogue_extra'] for k, r in original.items()
              if r['population'] == 'wider' and r['catalogue_extra']}
    assert len(extras) == len(set(extras.values())) == 17
    assert extras['A24'] == 'https://arxiv.org/abs/1106.1868'
    return passages, extras


def operations(passages, latest):
    slots = defaultdict(list)
    fixed = [r for r in passages if r["pool"] == "fixed"]
    assert [(r["id"], r["grade"]) for r in fixed if r["url"] == DISPUTED] == [
        ("A04", "W"), ("A11", "W"), ("A14", "C")]
    for r in fixed:
        if r["grade"] in ("W", "C", "T"):
            slots[r["id"]].append((r["url"], r["grade"]))
    assert len(slots) == 65 and sum(map(len, slots.values())) == 120
    single = {k for k, group in slots.items() if len(group) == 1}
    assert len(single) == 10
    for r in uses("second"):
        single.remove(r["id"])
        slots[r["id"]].append((r["applied_at"], r["grade"]))
    assert not single and all(len({u for u, g in group}) == 2 for group in slots.values())
    assert sum([g for u, g in v].count("W") == 2 for v in slots.values()) == 11
    for r in passages:
        if r["pool"] == "augmentation":
            slots[r["id"]].append((r["url"], r["grade"]))
    for r in uses("antecedents-eighteen"):
        if r["id"] in slots:
            assert (r["id"], r["assessment"]) == ("A16", "W")
            slots[r["id"]].append((r["application"], "W"))
    assert {k for k, v in slots.items() if len(v) > 2} == {"G16", "G35", "A16"}
    for r in latest:
        # G31 compares substeps only. Its recorded trade-off is still the best
        # evidence at the enclosing operation. C never adds a whole position.
        if r["id"] in slots and r["assessment"] == "W":
            slots[r["id"]].append((r["application"], "W"))
    return slots


def junctions():
    slots = {r["id"]: [(u, "W") for u in r["whole_sources"].split()]
             for r in read(R / "route-junctions.csv")}
    actual = [(r["id"], r["application"]) for name in ("transfers-sixteen", "end-combined", "j26-second")
              for r in uses(name) if r["assessment"] == "W"]
    assert sorted(actual) == sorted((k, u) for k, v in slots.items() for u, g in v)
    assert len(slots) == 34 and Counter(k for k, u in actual) == {"J24": 1, "J26": 2}
    return slots


def check_front(slots, front):
    # An independent assignment algorithm maximizes the number graded, the
    # number whole and their sum. Here the separate maxima can be attained
    # together or the sum falls short by one. In both cases the three bounds
    # exclude any better integer point. Counts are from enumeration alone.
    addresses = sorted({u for v in slots.values() for u, g in v})
    lookup = {u: j for j, u in enumerate(addresses)}
    graded = np.full((len(slots), len(lookup)), -np.inf)
    whole = graded.copy()
    for i, options in enumerate(slots.values()):
        for u, g in options:
            j = lookup[u]
            assert np.isneginf(graded[i, j])
            graded[i, j], whole[i, j] = bool(g), g == "W"

    def best(mat):
        pos = linear_sum_assignment(mat, maximize=True)
        assert len(pos[0]) == len(slots)
        return int(mat[pos].sum())

    a, b = best(graded), best(whole)
    combined = best(graded + whole)
    if combined == a + b:
        assert set(front) == {(a, b)}
    else:
        assert combined == a + b - 1
        assert set(front) == {(a, b-1), (a-1, b)}


def wider(passages, latest, extras, out):
    slots = defaultdict(list)
    old = read(R / "wider-addresses.csv")
    for r in old:
        slots[r["id"]].append((r["url"], r["chosen_grade"]))
    assert len(slots) == 197 and len(old) == 394
    assert {(r["id"], r["slot"], r["url"], r["chosen_grade"]) for r in old} == {
        (r["id"], r["slot"], r["url"], r["grade"]) for r in passages
        if r["id"] in slots and r["pool"] in ("wider-selected", "catalogue")}
    results = []

    def allocate(label, entries, expected, extra_ids=()):
        def add(k, url, grade):
            assert all(u != url for group in slots.values() for u, g in group)
            slots[k].append((url, grade))
        for r in entries:
            if r["id"] in slots:
                assert r["assessment"] in ("W", "C")
                add(r["id"], r["application"], r["assessment"])
        for k in extra_ids:
            add(k, extras[k], "")
        total, front = ENUM["all_plans"](slots)
        assert front == expected
        check_front(slots, front)
        counts = Counter(sum(g == "W" for u, g in group) for group in slots.values())
        for (graded, whole), n in sorted(front.items(), reverse=True):
            results.append(dict(pool=label, rows=len(slots), options=sum(map(len, slots.values())),
                                one_or_more_W=len(slots)-counts[0], two_W=counts[2],
                                full_assignments=total, distinct_graded=graded,
                                distinct_whole=whole, optimal_assignments=n))
        print(label, counts, "distinct-address optima", front)

    allocate("16", uses("additional") + uses("wider-sixteen"), {(174, 87): 128, (173, 88): 128})
    allocate("18", uses("antecedents-eighteen"), {(178, 89): 128, (177, 90): 128})
    allocate("26", latest, {(178, 92): 256, (177, 93): 256})
    main = {k: list(group) for k, group in slots.items()}
    assert {k for k, v in main.items() if sum(g == "W" for u, g in v) >= 2} == {"D10", "D50", "V08"}
    # Keep the C04, C07 and C16 comparisons separate as in wider-audit.md.
    allocate("26 plus three local comparisons", uses("applied"), {(178, 93): 512, (177, 94): 512})
    # The catalogue also stores a third lead outside the two original slots
    # on 17 rows. Offer each at grade zero. Only the A24 option is needed to
    # release Jones–Roberts for A25 and Cohn–Elkies for M11 at the same time.
    slots = {k: list(group) for k, group in main.items()}
    assert slots["A24"][0][0] == slots["A25"][1][0] and slots["A25"][1][1] == "W"
    assert slots["A24"][1][0] == slots["M11"][1][0] and slots["M11"][1][1] == "C"
    allocate("26 plus A24 lead", [], {(178, 93): 256}, ["A24"])
    slots["A24"].pop()
    allocate("26 plus 16 leads except A24", [], {(178, 92): 576, (177, 93): 576},
             sorted(set(extras) - {"A24"}))
    allocate("26 plus 17 leads", [], {(178, 93): 576}, ["A24"])
    allocate("26 plus 17 leads and three local comparisons", uses("applied"), {(178, 94): 1152})
    save(out / "scope-optima.csv", results)
    return main


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    rows = read(R / "grid-status.csv")
    passages, extras = baseline(rows)
    latest = uses("applications26")
    assert Counter((r["id"], r["assessment"]) for r in latest) == Counter(
        [(k, "W") for k in ("A02", "A05", "D08", "D13", "D21")] +
        [(k, "C") for k in ("G31", "G31", "G08", "A08", "A11", "D52")])
    assert all(r["independent"] == "unverified" for r in latest)
    # Optional A18 and A19 use one display under the English reconstruction rule.
    [a18] = uses("applications26-optional")
    [a19] = [r for r in uses("strip-nineteen") if r["assessment"] == "W"]
    assert (a18["id"], a18["assessment"], a19["id"]) == ("A18", "W", "A19")
    assert a18["application"].split("#")[0] == a19["application"].split("#")[0]
    assert a18["application"].endswith("#L1028-L1034") and a19["application"].endswith("#L979-L1036")
    assert a18["independent"] == a19["independent"] == "unverified"
    optional = {r["id"]: r["application"] for r in [a18, a19]}
    sources = {"operation": operations(passages, latest), "junction": junctions(),
               "wider": wider(passages, latest, extras, out)}
    for r in rows:
        k, pop = r["id"], r["population"]
        r.update(grade_26="", whole_count_26="", missing_whole_26="", missing_two_whole_26="",
                 whole_urls_26="", comparisons_26="", locator_on_hold="", whole_without_1512_03144="",
                 optional_url_26="", whole_if_reconstruction_26="", catalogue_extra_ungraded=extras.get(k, ""))
        if pop == "forwarding":
            assert k == "G07"
            continue
        v = sources[pop][k]
        urls = [u for u, g in v if g == "W"]
        assert len(set(urls)) == len(urls) <= 2
        assert all(u and len(u.split()) == 1 for u in urls)
        r.update(whole_count_26=len(urls), missing_whole_26=int(not urls),
                 missing_two_whole_26=int(len(urls) < 2), whole_urls_26=" ".join(urls),
                 comparisons_26=" ".join(f"applications26-uses.csv#L{i}" for i, x in enumerate(latest, 2)
                                         if x["id"] == k))
        if pop == "junction":
            assert r["junction_uses"] == str(len(urls)) and r["enclosing"] == "open"
        else:
            r["grade_26"] = min((g for u, g in v if g), key="WCT".index)
            assert r["grade_26"] == ("W" if k in {"D08", "D13", "D21"} else r["supplemental_or_provisional"])
        if pop == "operation":
            assert r["missing_whole"] == str(int(not urls))
            assert r["missing_two_whole"] == str(int(len(urls) < 2 or k in {"A02", "A05"}))
            r["locator_on_hold"] = next((g for u, g in v if u == DISPUTED), "")
            r["whole_without_1512_03144"] = len(urls) - int(DISPUTED in urls)
            r["optional_url_26"] = optional.get(k, "")
            r["whole_if_reconstruction_26"] = len(urls) + int(k in optional)
    for pop, (missing, short) in {"operation": (31, 52), "junction": (32, 33), "wider": (96, 194)}.items():
        group = [r for r in rows if r["population"] == pop]
        assert {r["id"] for r in group} == set(sources[pop])
        assert sum(r["missing_whole_26"] for r in group) == missing
        assert sum(r["missing_two_whole_26"] for r in group) == short
        print(pop, len(group), "without one", missing, "without two", short)
    ops = [r for r in rows if r["population"] == "operation"]
    assert Counter(r["grade_26"] for r in ops) == {"W": 34, "C": 30, "T": 1}
    assert Counter(r["whole_without_1512_03144"] for r in ops) == {0: 32, 1: 21, 2: 12}
    assert {r["id"] for r in ops if r["if_reconstruction_accepted"] != r["grade_26"]} == {"A19"}
    assert Counter(r["whole_if_reconstruction_26"] for r in ops) == {0: 30, 1: 21, 2: 14}
    assert {r["id"] for r in rows if r["consumer_24"] == "conditional"} == set(
        "G08 G13 G14 G17 G31 J09 J12 J14 J16 J18 J20".split())
    save(out / "scope-status.csv", rows)


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run(Path(sys.argv[1]))
